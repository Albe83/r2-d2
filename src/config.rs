//! Service configuration from YAML, environment and command line.
//! Precedence: command line > environment > YAML file > built-in defaults.

use std::{
    env, fmt, fs,
    path::{Path, PathBuf},
    time::Duration,
};

use clap::Parser;
use reqwest::Url;
use serde::Deserialize;
use serde_json::{Value, json};

const SCHEMA: &str = include_str!("../config.schema.json");
const DEFAULT_CONFIG_FILE: &str = "r2d2.yaml";

pub(crate) const DEFAULT_LISTEN: &str = "127.0.0.1:8080";
pub(crate) const DEFAULT_LLAMA_URL: &str = "http://127.0.0.1:8081/completion";
pub(crate) const DEFAULT_LLAMA_TIMEOUT_SECS: u64 = 30;

#[derive(Debug, PartialEq, Eq)]
pub(crate) struct ConfigError(String);

impl fmt::Display for ConfigError {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        formatter.write_str(&self.0)
    }
}

impl std::error::Error for ConfigError {}

#[derive(Debug, Clone, PartialEq, Eq)]
pub(crate) struct Config {
    pub(crate) server: ServerConfig,
    pub(crate) llama: LlamaConfig,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub(crate) struct ServerConfig {
    pub(crate) listen: String,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub(crate) struct LlamaConfig {
    pub(crate) url: Url,
    pub(crate) timeout: Duration,
}

#[derive(Debug, Parser)]
#[command(
    name = "r2d2",
    version,
    about = "System One decision service for LiteLLM backed by llama.cpp"
)]
struct Cli {
    /// YAML configuration file (overrides R2D2_CONFIG and ./r2d2.yaml)
    #[arg(long, value_name = "PATH")]
    config: Option<PathBuf>,

    /// Listen address (overrides R2D2_SERVER_LISTEN and server.listen)
    #[arg(long = "server-listen", value_name = "ADDRESS")]
    server_listen: Option<String>,

    /// llama.cpp completion endpoint (overrides R2D2_LLAMA_URL and llama.url)
    #[arg(long = "llama-url", value_name = "URL")]
    llama_url: Option<String>,

    /// Backend timeout in seconds (overrides R2D2_LLAMA_TIMEOUT and llama.timeout)
    #[arg(long = "llama-timeout", value_name = "SECONDS")]
    llama_timeout: Option<u64>,
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
struct FileConfig {
    server: Option<FileServer>,
    llama: Option<FileLlama>,
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
struct FileServer {
    listen: Option<String>,
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
struct FileLlama {
    url: Option<String>,
    timeout: Option<u64>,
}

#[derive(Debug, Default)]
struct EnvValues {
    config: Option<String>,
    server_listen: Option<String>,
    llama_url: Option<String>,
    llama_timeout: Option<String>,
}

impl EnvValues {
    fn read() -> Result<Self, ConfigError> {
        Ok(Self {
            config: env_var("R2D2_CONFIG")?,
            server_listen: env_var("R2D2_SERVER_LISTEN")?,
            llama_url: env_var("R2D2_LLAMA_URL")?,
            llama_timeout: env_var("R2D2_LLAMA_TIMEOUT")?,
        })
    }
}

fn env_var(name: &str) -> Result<Option<String>, ConfigError> {
    match env::var(name) {
        Ok(value) => Ok(Some(value)),
        Err(env::VarError::NotPresent) => Ok(None),
        Err(env::VarError::NotUnicode(_)) => Err(ConfigError(format!("{name} is not valid UTF-8"))),
    }
}

pub(crate) fn load() -> Result<Config, ConfigError> {
    let cli = Cli::parse();
    let env = EnvValues::read()?;
    let cwd = env::current_dir()
        .map_err(|error| ConfigError(format!("cannot determine current directory: {error}")))?;
    resolve(&cli, &env, &cwd)
}

fn resolve(cli: &Cli, env: &EnvValues, cwd: &Path) -> Result<Config, ConfigError> {
    let FileConfig { server, llama } = load_file(cli, env, cwd)?;
    let file_listen = server.and_then(|server| server.listen);
    let (file_url, file_timeout) = llama
        .map(|llama| (llama.url, llama.timeout))
        .unwrap_or((None, None));

    let listen = cli
        .server_listen
        .clone()
        .or_else(|| env.server_listen.clone())
        .or(file_listen)
        .unwrap_or_else(|| DEFAULT_LISTEN.to_owned());
    if listen.is_empty() {
        return Err(ConfigError("server.listen must not be empty".into()));
    }

    let url_text = cli
        .llama_url
        .clone()
        .or_else(|| env.llama_url.clone())
        .or(file_url)
        .unwrap_or_else(|| DEFAULT_LLAMA_URL.to_owned());
    let url = Url::parse(&url_text)
        .map_err(|error| ConfigError(format!("invalid llama.url: {error}")))?;
    if url.scheme() != "http" || url.host().is_none() {
        return Err(ConfigError(
            "llama.url must be an HTTP endpoint with a host".into(),
        ));
    }

    let timeout_secs = match (cli.llama_timeout, &env.llama_timeout) {
        (Some(timeout), _) => timeout,
        (None, Some(raw)) => parse_timeout_env(raw)?,
        (None, None) => file_timeout.unwrap_or(DEFAULT_LLAMA_TIMEOUT_SECS),
    };
    if timeout_secs == 0 {
        return Err(ConfigError(
            "llama.timeout must be at least 1 second".into(),
        ));
    }

    Ok(Config {
        server: ServerConfig { listen },
        llama: LlamaConfig {
            url,
            timeout: Duration::from_secs(timeout_secs),
        },
    })
}

fn parse_timeout_env(raw: &str) -> Result<u64, ConfigError> {
    raw.parse::<u64>().map_err(|_| {
        ConfigError(format!(
            "R2D2_LLAMA_TIMEOUT must be a positive integer, got {raw:?}"
        ))
    })
}

fn load_file(cli: &Cli, env: &EnvValues, cwd: &Path) -> Result<FileConfig, ConfigError> {
    let (path, explicit) = if let Some(path) = &cli.config {
        if path.as_os_str().is_empty() {
            return Err(ConfigError("--config path must not be empty".into()));
        }
        (Some(path.clone()), true)
    } else if let Some(path) = &env.config {
        if path.is_empty() {
            return Err(ConfigError("R2D2_CONFIG must not be empty".into()));
        }
        (Some(PathBuf::from(path)), true)
    } else {
        let path = cwd.join(DEFAULT_CONFIG_FILE);
        if path.exists() {
            (Some(path), false)
        } else {
            (None, false)
        }
    };

    let Some(path) = path else {
        return Ok(FileConfig::default());
    };
    match fs::read_to_string(&path) {
        Ok(text) => {
            parse_file(&text).map_err(|error| ConfigError(format!("{}: {error}", path.display())))
        }
        Err(error) if !explicit && error.kind() == std::io::ErrorKind::NotFound => {
            Ok(FileConfig::default())
        }
        Err(error) => Err(ConfigError(format!(
            "cannot read config file {}: {error}",
            path.display()
        ))),
    }
}

fn parse_file(text: &str) -> Result<FileConfig, ConfigError> {
    let yaml: serde_yaml::Value = serde_yaml::from_str(text)
        .map_err(|error| ConfigError(format!("invalid YAML: {error}")))?;
    let document = if yaml.is_null() {
        json!({})
    } else {
        serde_json::to_value(yaml)
            .map_err(|error| ConfigError(format!("invalid YAML document: {error}")))?
    };
    validate_schema(&document)?;
    serde_json::from_value(document)
        .map_err(|error| ConfigError(format!("invalid configuration: {error}")))
}

fn validate_schema(document: &Value) -> Result<(), ConfigError> {
    let schema: Value =
        serde_json::from_str(SCHEMA).expect("embedded configuration schema must be valid JSON");
    let validator = jsonschema::validator_for(&schema)
        .map_err(|error| ConfigError(format!("invalid embedded configuration schema: {error}")))?;
    let messages: Vec<String> = validator
        .iter_errors(document)
        .map(|error| {
            let path = error.instance_path().to_string();
            if path.is_empty() || path == "/" {
                error.to_string()
            } else {
                format!("{path}: {error}")
            }
        })
        .collect();
    if messages.is_empty() {
        Ok(())
    } else {
        Err(ConfigError(format!(
            "configuration does not match schema: {}",
            messages.join("; ")
        )))
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::sync::atomic::{AtomicUsize, Ordering};

    fn cli() -> Cli {
        Cli {
            config: None,
            server_listen: None,
            llama_url: None,
            llama_timeout: None,
        }
    }

    fn env() -> EnvValues {
        EnvValues::default()
    }

    struct TempDir(PathBuf);

    impl TempDir {
        fn new() -> Self {
            static NEXT: AtomicUsize = AtomicUsize::new(0);
            let path = env::temp_dir().join(format!(
                "r2d2-config-test-{}-{}",
                std::process::id(),
                NEXT.fetch_add(1, Ordering::Relaxed)
            ));
            fs::create_dir_all(&path).unwrap();
            Self(path)
        }

        fn write(&self, name: &str, content: &str) -> PathBuf {
            let path = self.0.join(name);
            fs::write(&path, content).unwrap();
            path
        }
    }

    impl Drop for TempDir {
        fn drop(&mut self) {
            let _ = fs::remove_dir_all(&self.0);
        }
    }

    fn file_yaml(listen: &str, url: &str, timeout: u64) -> String {
        format!("server:\n  listen: {listen}\nllama:\n  url: {url}\n  timeout: {timeout}\n")
    }

    #[test]
    fn uses_defaults_without_a_config_file() {
        let dir = TempDir::new();
        let config = resolve(&cli(), &env(), &dir.0).unwrap();
        assert_eq!(config.server.listen, DEFAULT_LISTEN);
        assert_eq!(config.llama.url.as_str(), DEFAULT_LLAMA_URL);
        assert_eq!(config.llama.timeout, Duration::from_secs(30));
    }

    #[test]
    fn applies_cli_env_file_precedence_per_field() {
        let dir = TempDir::new();
        dir.write(
            "r2d2.yaml",
            &file_yaml("127.0.0.1:1001", "http://127.0.0.1:1002/completion", 5),
        );
        let mut env = env();
        env.server_listen = Some("127.0.0.1:2001".into());
        env.llama_url = Some("http://127.0.0.1:2002/completion".into());
        env.llama_timeout = Some("7".into());
        let mut cli = cli();
        cli.server_listen = Some("127.0.0.1:3001".into());
        cli.llama_timeout = Some(9);

        let config = resolve(&cli, &env, &dir.0).unwrap();
        assert_eq!(config.server.listen, "127.0.0.1:3001");
        assert_eq!(
            config.llama.url.as_str(),
            "http://127.0.0.1:2002/completion"
        );
        assert_eq!(config.llama.timeout, Duration::from_secs(9));
    }

    #[test]
    fn file_values_survive_partial_overrides() {
        let dir = TempDir::new();
        dir.write(
            "r2d2.yaml",
            &file_yaml("127.0.0.1:1001", "http://127.0.0.1:1002/completion", 5),
        );
        let mut cli = cli();
        cli.llama_url = Some("http://127.0.0.1:3002/completion".into());

        let config = resolve(&cli, &env(), &dir.0).unwrap();
        assert_eq!(config.server.listen, "127.0.0.1:1001");
        assert_eq!(
            config.llama.url.as_str(),
            "http://127.0.0.1:3002/completion"
        );
        assert_eq!(config.llama.timeout, Duration::from_secs(5));
    }

    #[test]
    fn config_path_precedence_is_cli_then_env_then_default() {
        let dir = TempDir::new();
        dir.write(
            "r2d2.yaml",
            &file_yaml("127.0.0.1:1001", "http://127.0.0.1:1002/completion", 5),
        );
        let env_file = dir.write(
            "env.yaml",
            &file_yaml("127.0.0.1:2001", "http://127.0.0.1:2002/completion", 6),
        );
        let cli_file = dir.write(
            "cli.yaml",
            &file_yaml("127.0.0.1:3001", "http://127.0.0.1:3002/completion", 7),
        );

        let from_default = resolve(&cli(), &env(), &dir.0).unwrap();
        assert_eq!(from_default.server.listen, "127.0.0.1:1001");

        let mut env_with_path = env();
        env_with_path.config = Some(env_file.to_string_lossy().into_owned());
        let from_env = resolve(&cli(), &env_with_path, &dir.0).unwrap();
        assert_eq!(from_env.server.listen, "127.0.0.1:2001");

        let mut cli_with_path = cli();
        cli_with_path.config = Some(cli_file);
        let from_cli = resolve(&cli_with_path, &env_with_path, &dir.0).unwrap();
        assert_eq!(from_cli.server.listen, "127.0.0.1:3001");
    }

    #[test]
    fn explicit_missing_config_file_fails() {
        let dir = TempDir::new();
        let mut cli = cli();
        cli.config = Some(dir.0.join("missing.yaml"));
        let error = resolve(&cli, &env(), &dir.0).unwrap_err();
        assert!(error.to_string().contains("cannot read config file"));
    }

    #[test]
    fn invalid_yaml_and_schema_are_rejected() {
        let invalid = [
            "server: [\n",
            "unknown: true\n",
            "server:\n  unknown: x\n",
            "server:\n  listen: \"\"\n",
            "server: []\n",
            "llama:\n  timeout: 0\n",
            "llama:\n  timeout: -1\n",
            "llama:\n  timeout: \"30\"\n",
            "llama:\n  url: ftp://127.0.0.1/completion\n",
            "llama:\n  url: http://\n",
        ];
        for text in invalid {
            assert!(parse_file(text).is_err(), "unexpectedly accepted: {text:?}");
        }
    }

    #[test]
    fn empty_file_is_an_empty_override() {
        let dir = TempDir::new();
        dir.write("r2d2.yaml", "# no overrides\n");
        let config = resolve(&cli(), &env(), &dir.0).unwrap();
        assert_eq!(config.server.listen, DEFAULT_LISTEN);
        assert_eq!(config.llama.timeout, Duration::from_secs(30));
    }

    #[test]
    fn invalid_env_and_zero_timeout_are_rejected() {
        let dir = TempDir::new();
        let mut invalid_timeout = env();
        invalid_timeout.llama_timeout = Some("abc".into());
        assert!(resolve(&cli(), &invalid_timeout, &dir.0).is_err());

        let mut zero_timeout = env();
        zero_timeout.llama_timeout = Some("0".into());
        assert!(resolve(&cli(), &zero_timeout, &dir.0).is_err());

        let mut cli_zero = cli();
        cli_zero.llama_timeout = Some(0);
        assert!(resolve(&cli_zero, &env(), &dir.0).is_err());

        let mut bad_url = env();
        bad_url.llama_url = Some("ftp://127.0.0.1/completion".into());
        assert!(resolve(&cli(), &bad_url, &dir.0).is_err());
    }

    #[test]
    fn cli_parses_hierarchical_flags() {
        let parsed = Cli::try_parse_from([
            "r2d2",
            "--config",
            "custom.yaml",
            "--server-listen",
            "127.0.0.1:9000",
            "--llama-url",
            "http://127.0.0.1:9001/completion",
            "--llama-timeout",
            "12",
        ])
        .unwrap();
        assert_eq!(parsed.config, Some(PathBuf::from("custom.yaml")));
        assert_eq!(parsed.server_listen.as_deref(), Some("127.0.0.1:9000"));
        assert_eq!(
            parsed.llama_url.as_deref(),
            Some("http://127.0.0.1:9001/completion")
        );
        assert_eq!(parsed.llama_timeout, Some(12));
    }

    #[test]
    fn embedded_schema_and_image_config_are_valid() {
        let schema: Value = serde_json::from_str(SCHEMA).unwrap();
        assert!(jsonschema::meta::is_valid(&schema));
        let image = parse_file(include_str!("../container/r2d2.yaml")).unwrap();
        assert_eq!(
            image.server.unwrap().listen.as_deref(),
            Some("0.0.0.0:8082")
        );
    }
}
