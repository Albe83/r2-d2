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

use crate::prompt::PromptProfile;

const SCHEMA: &str = include_str!("../config.schema.json");
const DEFAULT_CONFIG_FILE: &str = "r2d2.yaml";

pub(crate) const DEFAULT_LISTEN: &str = "127.0.0.1:8080";
pub(crate) const DEFAULT_LLAMA_URL: &str = "http://127.0.0.1:8081/v1/chat/completions";
pub(crate) const DEFAULT_LLAMA_TIMEOUT_SECS: u64 = 30;
pub(crate) const DEFAULT_LLAMA_MODEL: &str = "r2d2";
pub(crate) const DEFAULT_TEMPERATURE: f64 = 1.0;
pub(crate) const DEFAULT_TOP_K: u64 = 0;
pub(crate) const DEFAULT_TOP_P: f64 = 1.0;
pub(crate) const DEFAULT_MIN_P: f64 = 0.0;
pub(crate) const DEFAULT_REPEAT_PENALTY: f64 = 1.0;

#[derive(Debug, PartialEq, Eq)]
pub(crate) struct ConfigError(String);

impl fmt::Display for ConfigError {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        formatter.write_str(&self.0)
    }
}

impl std::error::Error for ConfigError {}

#[derive(Debug, Clone, PartialEq)]
pub(crate) struct Config {
    pub(crate) server: ServerConfig,
    pub(crate) llama: LlamaConfig,
    pub(crate) prompt: PromptConfig,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub(crate) struct ServerConfig {
    pub(crate) listen: String,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub(crate) struct PromptConfig {
    pub(crate) profile: PromptProfile,
}

#[derive(Debug, Clone, PartialEq)]
pub(crate) struct LlamaConfig {
    pub(crate) url: Url,
    pub(crate) timeout: Duration,
    pub(crate) model: String,
    pub(crate) reasoning_effort: ReasoningEffort,
    pub(crate) sampling: SamplingConfig,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub(crate) enum ReasoningEffort {
    None,
    Low,
    Medium,
    High,
}

impl ReasoningEffort {
    pub(crate) fn as_str(self) -> &'static str {
        match self {
            Self::None => "none",
            Self::Low => "low",
            Self::Medium => "medium",
            Self::High => "high",
        }
    }

    fn parse(raw: &str) -> Option<Self> {
        match raw {
            "none" => Some(Self::None),
            "low" => Some(Self::Low),
            "medium" => Some(Self::Medium),
            "high" => Some(Self::High),
            _ => None,
        }
    }
}

#[derive(Debug, Clone, PartialEq)]
pub(crate) struct SamplingConfig {
    pub(crate) temperature: f64,
    pub(crate) top_k: u64,
    pub(crate) top_p: f64,
    pub(crate) min_p: f64,
    pub(crate) repeat_penalty: f64,
}

impl Default for SamplingConfig {
    fn default() -> Self {
        Self {
            temperature: DEFAULT_TEMPERATURE,
            top_k: DEFAULT_TOP_K,
            top_p: DEFAULT_TOP_P,
            min_p: DEFAULT_MIN_P,
            repeat_penalty: DEFAULT_REPEAT_PENALTY,
        }
    }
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

    /// Prompt profile: r2d2-v1, cole-v1, colibri-v1 or colibri-v2 (overrides R2D2_PROMPT_PROFILE and prompt.profile)
    #[arg(long = "prompt-profile", value_name = "PROFILE")]
    prompt_profile: Option<String>,

    /// Listen address (overrides R2D2_SERVER_LISTEN and server.listen)
    #[arg(long = "server-listen", value_name = "ADDRESS")]
    server_listen: Option<String>,

    /// llama.cpp completion endpoint (overrides R2D2_LLAMA_URL and llama.url)
    #[arg(long = "llama-url", value_name = "URL")]
    llama_url: Option<String>,

    /// Backend timeout in seconds (overrides R2D2_LLAMA_TIMEOUT and llama.timeout)
    #[arg(long = "llama-timeout", value_name = "SECONDS")]
    llama_timeout: Option<u64>,

    /// Chat model identifier (overrides R2D2_LLAMA_MODEL and llama.model)
    #[arg(long = "llama-model", value_name = "NAME")]
    llama_model: Option<String>,

    /// Chat reasoning effort: none, low, medium or high (overrides R2D2_LLAMA_REASONING_EFFORT and llama.reasoning_effort)
    #[arg(long = "llama-reasoning-effort", value_name = "EFFORT")]
    llama_reasoning_effort: Option<String>,

    /// Sampling temperature (overrides R2D2_LLAMA_SAMPLING_TEMPERATURE and llama.sampling.temperature)
    #[arg(
        long = "llama-sampling-temperature",
        value_name = "NUMBER",
        allow_negative_numbers = true
    )]
    llama_sampling_temperature: Option<f64>,

    /// Sampling top-k; 0 disables it (overrides R2D2_LLAMA_SAMPLING_TOP_K and llama.sampling.top_k)
    #[arg(long = "llama-sampling-top-k", value_name = "COUNT")]
    llama_sampling_top_k: Option<u64>,

    /// Nucleus sampling top-p (overrides R2D2_LLAMA_SAMPLING_TOP_P and llama.sampling.top_p)
    #[arg(
        long = "llama-sampling-top-p",
        value_name = "PROBABILITY",
        allow_negative_numbers = true
    )]
    llama_sampling_top_p: Option<f64>,

    /// Minimum relative probability (overrides R2D2_LLAMA_SAMPLING_MIN_P and llama.sampling.min_p)
    #[arg(
        long = "llama-sampling-min-p",
        value_name = "PROBABILITY",
        allow_negative_numbers = true
    )]
    llama_sampling_min_p: Option<f64>,

    /// Repetition penalty; 1.0 disables it (overrides R2D2_LLAMA_SAMPLING_REPEAT_PENALTY and llama.sampling.repeat_penalty)
    #[arg(
        long = "llama-sampling-repeat-penalty",
        value_name = "PENALTY",
        allow_negative_numbers = true
    )]
    llama_sampling_repeat_penalty: Option<f64>,
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
struct FileConfig {
    server: Option<FileServer>,
    llama: Option<FileLlama>,
    prompt: Option<FilePrompt>,
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
struct FileServer {
    listen: Option<String>,
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
struct FilePrompt {
    profile: Option<String>,
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
struct FileLlama {
    url: Option<String>,
    timeout: Option<u64>,
    model: Option<String>,
    reasoning_effort: Option<String>,
    sampling: Option<FileSampling>,
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
struct FileSampling {
    temperature: Option<f64>,
    top_k: Option<u64>,
    top_p: Option<f64>,
    min_p: Option<f64>,
    repeat_penalty: Option<f64>,
}

#[derive(Debug, Default)]
struct EnvValues {
    config: Option<String>,
    server_listen: Option<String>,
    llama_url: Option<String>,
    llama_timeout: Option<String>,
    llama_model: Option<String>,
    llama_reasoning_effort: Option<String>,
    llama_sampling_temperature: Option<String>,
    llama_sampling_top_k: Option<String>,
    llama_sampling_top_p: Option<String>,
    llama_sampling_min_p: Option<String>,
    llama_sampling_repeat_penalty: Option<String>,
    prompt_profile: Option<String>,
}

impl EnvValues {
    fn read() -> Result<Self, ConfigError> {
        Ok(Self {
            config: env_var("R2D2_CONFIG")?,
            server_listen: env_var("R2D2_SERVER_LISTEN")?,
            llama_url: env_var("R2D2_LLAMA_URL")?,
            llama_timeout: env_var("R2D2_LLAMA_TIMEOUT")?,
            llama_model: env_var("R2D2_LLAMA_MODEL")?,
            llama_reasoning_effort: env_var("R2D2_LLAMA_REASONING_EFFORT")?,
            llama_sampling_temperature: env_var("R2D2_LLAMA_SAMPLING_TEMPERATURE")?,
            llama_sampling_top_k: env_var("R2D2_LLAMA_SAMPLING_TOP_K")?,
            llama_sampling_top_p: env_var("R2D2_LLAMA_SAMPLING_TOP_P")?,
            llama_sampling_min_p: env_var("R2D2_LLAMA_SAMPLING_MIN_P")?,
            llama_sampling_repeat_penalty: env_var("R2D2_LLAMA_SAMPLING_REPEAT_PENALTY")?,
            prompt_profile: env_var("R2D2_PROMPT_PROFILE")?,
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
    let FileConfig {
        server,
        llama,
        prompt,
    } = load_file(cli, env, cwd)?;
    let file_listen = server.and_then(|server| server.listen);
    let file_prompt_profile = prompt.and_then(|prompt| prompt.profile);
    let FileLlama {
        url: file_url,
        timeout: file_timeout,
        model: file_model,
        reasoning_effort: file_reasoning_effort,
        sampling,
    } = llama.unwrap_or_default();
    let FileSampling {
        temperature: file_temperature,
        top_k: file_top_k,
        top_p: file_top_p,
        min_p: file_min_p,
        repeat_penalty: file_repeat_penalty,
    } = sampling.unwrap_or_default();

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
    if !url.path().ends_with("/chat/completions") {
        return Err(ConfigError(
            "llama.url must point to a /chat/completions endpoint".into(),
        ));
    }

    let timeout_secs = resolve_u64(
        "R2D2_LLAMA_TIMEOUT",
        cli.llama_timeout,
        env.llama_timeout.as_deref(),
        file_timeout,
        DEFAULT_LLAMA_TIMEOUT_SECS,
    )?;
    if timeout_secs == 0 {
        return Err(ConfigError(
            "llama.timeout must be at least 1 second".into(),
        ));
    }

    let model = cli
        .llama_model
        .clone()
        .or_else(|| env.llama_model.clone())
        .or(file_model)
        .unwrap_or_else(|| DEFAULT_LLAMA_MODEL.to_owned());
    if model.trim().is_empty() {
        return Err(ConfigError("llama.model must not be empty".into()));
    }

    let reasoning_text = cli
        .llama_reasoning_effort
        .clone()
        .or_else(|| env.llama_reasoning_effort.clone())
        .or(file_reasoning_effort)
        .unwrap_or_else(|| "none".to_owned());
    let reasoning_effort = ReasoningEffort::parse(&reasoning_text).ok_or_else(|| {
        ConfigError(format!(
            "llama.reasoning_effort must be one of none, low, medium, high, got {reasoning_text:?}"
        ))
    })?;

    let temperature = resolve_f64(
        "llama.sampling.temperature",
        "R2D2_LLAMA_SAMPLING_TEMPERATURE",
        cli.llama_sampling_temperature,
        env.llama_sampling_temperature.as_deref(),
        file_temperature,
        DEFAULT_TEMPERATURE,
    )?;
    if temperature < 0.0 {
        return Err(ConfigError(
            "llama.sampling.temperature must be at least 0".into(),
        ));
    }

    let top_k = resolve_u64(
        "R2D2_LLAMA_SAMPLING_TOP_K",
        cli.llama_sampling_top_k,
        env.llama_sampling_top_k.as_deref(),
        file_top_k,
        DEFAULT_TOP_K,
    )?;

    let top_p = resolve_f64(
        "llama.sampling.top_p",
        "R2D2_LLAMA_SAMPLING_TOP_P",
        cli.llama_sampling_top_p,
        env.llama_sampling_top_p.as_deref(),
        file_top_p,
        DEFAULT_TOP_P,
    )?;
    if !(0.0..=1.0).contains(&top_p) {
        return Err(ConfigError(
            "llama.sampling.top_p must be between 0 and 1".into(),
        ));
    }

    let min_p = resolve_f64(
        "llama.sampling.min_p",
        "R2D2_LLAMA_SAMPLING_MIN_P",
        cli.llama_sampling_min_p,
        env.llama_sampling_min_p.as_deref(),
        file_min_p,
        DEFAULT_MIN_P,
    )?;
    if !(0.0..=1.0).contains(&min_p) {
        return Err(ConfigError(
            "llama.sampling.min_p must be between 0 and 1".into(),
        ));
    }

    let repeat_penalty = resolve_f64(
        "llama.sampling.repeat_penalty",
        "R2D2_LLAMA_SAMPLING_REPEAT_PENALTY",
        cli.llama_sampling_repeat_penalty,
        env.llama_sampling_repeat_penalty.as_deref(),
        file_repeat_penalty,
        DEFAULT_REPEAT_PENALTY,
    )?;
    if repeat_penalty <= 0.0 {
        return Err(ConfigError(
            "llama.sampling.repeat_penalty must be greater than 0".into(),
        ));
    }

    let prompt_text = cli
        .prompt_profile
        .clone()
        .or_else(|| env.prompt_profile.clone())
        .or(file_prompt_profile)
        .unwrap_or_else(|| PromptProfile::R2d2V1.as_str().to_owned());
    let prompt_profile = PromptProfile::parse(&prompt_text).ok_or_else(|| {
        ConfigError(format!(
            "prompt.profile must be one of r2d2-v1, cole-v1, colibri-v1 or colibri-v2, got {prompt_text:?}"
        ))
    })?;

    Ok(Config {
        server: ServerConfig { listen },
        llama: LlamaConfig {
            url,
            timeout: Duration::from_secs(timeout_secs),
            model,
            reasoning_effort,
            sampling: SamplingConfig {
                temperature,
                top_k,
                top_p,
                min_p,
                repeat_penalty,
            },
        },
        prompt: PromptConfig {
            profile: prompt_profile,
        },
    })
}

fn resolve_u64(
    env_name: &str,
    cli: Option<u64>,
    env: Option<&str>,
    file: Option<u64>,
    default: u64,
) -> Result<u64, ConfigError> {
    match (cli, env) {
        (Some(value), _) => Ok(value),
        (None, Some(raw)) => raw.parse::<u64>().map_err(|_| {
            ConfigError(format!(
                "{env_name} must be a non-negative integer, got {raw:?}"
            ))
        }),
        (None, None) => Ok(file.unwrap_or(default)),
    }
}

fn resolve_f64(
    name: &str,
    env_name: &str,
    cli: Option<f64>,
    env: Option<&str>,
    file: Option<f64>,
    default: f64,
) -> Result<f64, ConfigError> {
    let value = match (cli, env) {
        (Some(value), _) => value,
        (None, Some(raw)) => raw
            .parse::<f64>()
            .map_err(|_| ConfigError(format!("{env_name} must be a finite number, got {raw:?}")))?,
        (None, None) => file.unwrap_or(default),
    };
    if !value.is_finite() {
        return Err(ConfigError(format!("{name} must be a finite number")));
    }
    Ok(value)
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
            prompt_profile: None,
            server_listen: None,
            llama_url: None,
            llama_timeout: None,
            llama_model: None,
            llama_reasoning_effort: None,
            llama_sampling_temperature: None,
            llama_sampling_top_k: None,
            llama_sampling_top_p: None,
            llama_sampling_min_p: None,
            llama_sampling_repeat_penalty: None,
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
        assert_eq!(config.llama.model, DEFAULT_LLAMA_MODEL);
        assert_eq!(config.llama.reasoning_effort, ReasoningEffort::None);
        assert_eq!(config.llama.sampling, SamplingConfig::default());
        assert_eq!(config.prompt.profile, PromptProfile::R2d2V1);
    }

    #[test]
    fn prompt_profile_follows_cli_env_file_precedence_and_rejects_unknown() {
        let dir = TempDir::new();
        dir.write("r2d2.yaml", "prompt:\n  profile: cole-v1\n");
        let from_file = resolve(&cli(), &env(), &dir.0).unwrap();
        assert_eq!(from_file.prompt.profile, PromptProfile::ColeV1);

        let mut from_env_values = env();
        from_env_values.prompt_profile = Some("r2d2-v1".into());
        let from_env = resolve(&cli(), &from_env_values, &dir.0).unwrap();
        assert_eq!(from_env.prompt.profile, PromptProfile::R2d2V1);

        let mut from_cli = cli();
        from_cli.prompt_profile = Some("cole-v1".into());
        let cli_result = resolve(&from_cli, &from_env_values, &dir.0).unwrap();
        assert_eq!(cli_result.prompt.profile, PromptProfile::ColeV1);

        for (name, expected) in [
            ("r2d2-v1", PromptProfile::R2d2V1),
            ("cole-v1", PromptProfile::ColeV1),
            ("colibri-v1", PromptProfile::ColibriV1),
            ("colibri-v2", PromptProfile::ColibriV2),
        ] {
            let mut profile_cli = cli();
            profile_cli.prompt_profile = Some(name.into());
            assert_eq!(
                resolve(&profile_cli, &env(), &dir.0)
                    .unwrap()
                    .prompt
                    .profile,
                expected
            );
        }

        let mut bad_cli = cli();
        bad_cli.prompt_profile = Some("prompt-v2".into());
        assert!(resolve(&bad_cli, &env(), &dir.0).is_err());

        let mut bad_env = env();
        bad_env.prompt_profile = Some("prompt-v2".into());
        assert!(resolve(&cli(), &bad_env, &dir.0).is_err());

        let bad_dir = TempDir::new();
        bad_dir.write("r2d2.yaml", "prompt:\n  profile: prompt-v2\n");
        assert!(resolve(&cli(), &env(), &bad_dir.0).is_err());
    }

    #[test]
    fn llama_parameters_follow_cli_env_file_precedence() {
        let dir = TempDir::new();
        dir.write(
            "r2d2.yaml",
            "llama:\n  model: file-model\n  reasoning_effort: high\n  sampling:\n    temperature: 0.1\n    top_k: 1\n    top_p: 0.2\n    min_p: 0.3\n    repeat_penalty: 1.4\n",
        );
        let mut env = env();
        env.llama_model = Some("env-model".into());
        env.llama_sampling_temperature = Some("0.5".into());
        env.llama_sampling_top_p = Some("0.6".into());
        env.llama_sampling_repeat_penalty = Some("1.7".into());
        let mut cli = cli();
        cli.llama_model = Some("cli-model".into());
        cli.llama_sampling_temperature = Some(0.9);
        cli.llama_sampling_top_k = Some(42);

        let config = resolve(&cli, &env, &dir.0).unwrap();
        assert_eq!(config.llama.model, "cli-model");
        assert_eq!(config.llama.reasoning_effort, ReasoningEffort::High);
        assert_eq!(config.llama.sampling.temperature, 0.9);
        assert_eq!(config.llama.sampling.top_k, 42);
        assert_eq!(config.llama.sampling.top_p, 0.6);
        assert_eq!(config.llama.sampling.min_p, 0.3);
        assert_eq!(config.llama.sampling.repeat_penalty, 1.7);
    }

    #[test]
    fn applies_cli_env_file_precedence_per_field() {
        let dir = TempDir::new();
        dir.write(
            "r2d2.yaml",
            &file_yaml(
                "127.0.0.1:1001",
                "http://127.0.0.1:1002/v1/chat/completions",
                5,
            ),
        );
        let mut env = env();
        env.server_listen = Some("127.0.0.1:2001".into());
        env.llama_url = Some("http://127.0.0.1:2002/v1/chat/completions".into());
        env.llama_timeout = Some("7".into());
        let mut cli = cli();
        cli.server_listen = Some("127.0.0.1:3001".into());
        cli.llama_timeout = Some(9);

        let config = resolve(&cli, &env, &dir.0).unwrap();
        assert_eq!(config.server.listen, "127.0.0.1:3001");
        assert_eq!(
            config.llama.url.as_str(),
            "http://127.0.0.1:2002/v1/chat/completions"
        );
        assert_eq!(config.llama.timeout, Duration::from_secs(9));
    }

    #[test]
    fn file_values_survive_partial_overrides() {
        let dir = TempDir::new();
        dir.write(
            "r2d2.yaml",
            &file_yaml(
                "127.0.0.1:1001",
                "http://127.0.0.1:1002/v1/chat/completions",
                5,
            ),
        );
        let mut cli = cli();
        cli.llama_url = Some("http://127.0.0.1:3002/v1/chat/completions".into());

        let config = resolve(&cli, &env(), &dir.0).unwrap();
        assert_eq!(config.server.listen, "127.0.0.1:1001");
        assert_eq!(
            config.llama.url.as_str(),
            "http://127.0.0.1:3002/v1/chat/completions"
        );
        assert_eq!(config.llama.timeout, Duration::from_secs(5));
    }

    #[test]
    fn config_path_precedence_is_cli_then_env_then_default() {
        let dir = TempDir::new();
        dir.write(
            "r2d2.yaml",
            &file_yaml(
                "127.0.0.1:1001",
                "http://127.0.0.1:1002/v1/chat/completions",
                5,
            ),
        );
        let env_file = dir.write(
            "env.yaml",
            &file_yaml(
                "127.0.0.1:2001",
                "http://127.0.0.1:2002/v1/chat/completions",
                6,
            ),
        );
        let cli_file = dir.write(
            "cli.yaml",
            &file_yaml(
                "127.0.0.1:3001",
                "http://127.0.0.1:3002/v1/chat/completions",
                7,
            ),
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
            "llama:\n  url: ftp://127.0.0.1/v1/chat/completions\n",
            "llama:\n  url: http://\n",
            "llama:\n  url: http://127.0.0.1:8081/completion\n",
            "llama:\n  model: \"\"\n",
            "llama:\n  reasoning_effort: extreme\n",
            "llama:\n  sampling:\n    unknown: 1\n",
            "llama:\n  sampling:\n    temperature: -0.1\n",
            "llama:\n  sampling:\n    top_k: -1\n",
            "llama:\n  sampling:\n    top_p: 1.1\n",
            "llama:\n  sampling:\n    min_p: -0.1\n",
            "llama:\n  sampling:\n    repeat_penalty: 0\n",
            "prompt:\n  profile: unknown\n",
            "prompt:\n  unknown: true\n",
            "prompt: cole-v1\n",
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
        bad_url.llama_url = Some("ftp://127.0.0.1/v1/chat/completions".into());
        assert!(resolve(&cli(), &bad_url, &dir.0).is_err());

        let mut wrong_path = env();
        wrong_path.llama_url = Some("http://127.0.0.1:8081/completion".into());
        assert!(resolve(&cli(), &wrong_path, &dir.0).is_err());

        let mut wrong_path_cli = cli();
        wrong_path_cli.llama_url = Some("http://127.0.0.1:8081/completion".into());
        assert!(resolve(&wrong_path_cli, &env(), &dir.0).is_err());
    }

    #[test]
    fn invalid_llama_parameter_env_values_are_rejected() {
        let dir = TempDir::new();
        let cases: [fn(&mut EnvValues); 9] = [
            |env: &mut EnvValues| env.prompt_profile = Some("turbo".into()),
            |env: &mut EnvValues| env.llama_model = Some(" ".into()),
            |env: &mut EnvValues| env.llama_reasoning_effort = Some("turbo".into()),
            |env: &mut EnvValues| env.llama_sampling_temperature = Some("NaN".into()),
            |env: &mut EnvValues| env.llama_sampling_temperature = Some("-1".into()),
            |env: &mut EnvValues| env.llama_sampling_top_k = Some("-1".into()),
            |env: &mut EnvValues| env.llama_sampling_top_p = Some("1.5".into()),
            |env: &mut EnvValues| env.llama_sampling_min_p = Some("-0.1".into()),
            |env: &mut EnvValues| env.llama_sampling_repeat_penalty = Some("0".into()),
        ];
        for case in cases {
            let mut env = env();
            case(&mut env);
            assert!(resolve(&cli(), &env, &dir.0).is_err());
        }
    }

    #[test]
    fn cli_parses_hierarchical_flags() {
        let parsed = Cli::try_parse_from([
            "r2d2",
            "--config",
            "custom.yaml",
            "--prompt-profile",
            "cole-v1",
            "--server-listen",
            "127.0.0.1:9000",
            "--llama-url",
            "http://127.0.0.1:9001/v1/chat/completions",
            "--llama-timeout",
            "12",
            "--llama-model",
            "qwen4-35b",
            "--llama-reasoning-effort",
            "low",
            "--llama-sampling-temperature",
            "0.25",
            "--llama-sampling-top-k",
            "40",
            "--llama-sampling-top-p",
            "0.9",
            "--llama-sampling-min-p",
            "0.05",
            "--llama-sampling-repeat-penalty",
            "1.1",
        ])
        .unwrap();
        assert_eq!(parsed.config, Some(PathBuf::from("custom.yaml")));
        assert_eq!(parsed.prompt_profile.as_deref(), Some("cole-v1"));
        assert_eq!(parsed.server_listen.as_deref(), Some("127.0.0.1:9000"));
        assert_eq!(
            parsed.llama_url.as_deref(),
            Some("http://127.0.0.1:9001/v1/chat/completions")
        );
        assert_eq!(parsed.llama_timeout, Some(12));
        assert_eq!(parsed.llama_model.as_deref(), Some("qwen4-35b"));
        assert_eq!(parsed.llama_reasoning_effort.as_deref(), Some("low"));
        assert_eq!(parsed.llama_sampling_temperature, Some(0.25));
        assert_eq!(parsed.llama_sampling_top_k, Some(40));
        assert_eq!(parsed.llama_sampling_top_p, Some(0.9));
        assert_eq!(parsed.llama_sampling_min_p, Some(0.05));
        assert_eq!(parsed.llama_sampling_repeat_penalty, Some(1.1));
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
