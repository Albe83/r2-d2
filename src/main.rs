#[expect(dead_code, reason = "Module API reserved for the first implementation")]
mod decision;
#[expect(dead_code, reason = "Module API reserved for the first implementation")]
mod http;
#[expect(dead_code, reason = "Module API reserved for the first implementation")]
mod llama;
#[expect(dead_code, reason = "Module API reserved for the first implementation")]
mod prompt;
#[expect(dead_code, reason = "Module API reserved for the first implementation")]
mod systemone;

fn main() {
    println!("{} {}", env!("CARGO_PKG_NAME"), env!("CARGO_PKG_VERSION"));
}
