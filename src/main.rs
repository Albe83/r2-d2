mod decision;
mod http;
mod llama;
mod prompt;
mod systemone;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let addr = std::env::var("R2D2_LISTEN").unwrap_or_else(|_| "127.0.0.1:8080".into());
    let endpoint = std::env::var("R2D2_LLAMA_URL")
        .unwrap_or_else(|_| "http://127.0.0.1:8081/completion".into());
    let endpoint = reqwest::Url::parse(&endpoint)?;
    if endpoint.scheme() != "http" || endpoint.host().is_none() {
        return Err("R2D2_LLAMA_URL must be an HTTP endpoint".into());
    }
    let client = llama::LlamaClient::new(endpoint)?;
    let listener = tokio::net::TcpListener::bind(addr).await?;
    eprintln!("R2D2 listening on http://{}", listener.local_addr()?);
    axum::serve(listener, http::router(client)).await?;
    Ok(())
}
