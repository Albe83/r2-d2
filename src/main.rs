#[expect(dead_code, reason = "Module API reserved for the first implementation")]
mod decision;
mod http;
#[expect(dead_code, reason = "Module API reserved for the first implementation")]
mod llama;
#[expect(dead_code, reason = "Module API reserved for the first implementation")]
mod prompt;
mod systemone;

#[tokio::main]
async fn main() -> std::io::Result<()> {
    let addr = std::env::var("R2D2_LISTEN").unwrap_or_else(|_| "127.0.0.1:8080".into());
    let listener = tokio::net::TcpListener::bind(addr).await?;
    eprintln!("R2D2 stub listening on http://{}", listener.local_addr()?);
    axum::serve(listener, http::router()).await
}
