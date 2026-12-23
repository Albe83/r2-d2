mod config;
mod decision;
mod http;
mod llama;
mod prompt;
mod systemone;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let config::Config {
        server,
        llama: llama_config,
    } = config::load()?;
    let client = llama::LlamaClient::new(llama_config)?;
    let listener = tokio::net::TcpListener::bind(server.listen.as_str()).await?;
    eprintln!("R2D2 listening on http://{}", listener.local_addr()?);
    axum::serve(listener, http::router(client)).await?;
    Ok(())
}
