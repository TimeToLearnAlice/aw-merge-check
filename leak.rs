// Does a listener that was already closed stay open in a program another thread started?
use std::net::{TcpListener, TcpStream};
use std::process::{Command, Stdio};
use std::sync::atomic::{AtomicBool, Ordering};
use std::time::{Duration, Instant};
static STOP: AtomicBool = AtomicBool::new(false);
fn main() {
    let spawners: Vec<_> = (0..3).map(|_| std::thread::spawn(|| {
        let mut n = 0u32;
        while !STOP.load(Ordering::Relaxed) {
            let mut c = Command::new("/bin/sleep").arg("0.05").stdout(Stdio::null()).spawn().unwrap();
            n += 1;
            if n % 8 == 0 { c.wait().unwrap(); } else { std::thread::spawn(move || c.wait()); }
        }
        n
    })).collect();
    let end = Instant::now() + Duration::from_secs(120);
    let (mut tries, mut taken) = (0u32, 0u32);
    while Instant::now() < end {
        let port = TcpListener::bind("127.0.0.1:0").unwrap().local_addr().unwrap().port();
        std::thread::sleep(Duration::from_millis(5));
        tries += 1;
        if let Ok(s) = TcpStream::connect(("127.0.0.1", port)) {
            // A connection to itself is something else.
            if s.local_addr().unwrap() != s.peer_addr().unwrap() { taken += 1; }
        }
    }
    STOP.store(true, Ordering::Relaxed);
    let spawned: u32 = spawners.into_iter().map(|t| t.join().unwrap()).sum();
    println!("RESULT ports tried {tries}, still answered after closing {taken}, programs started {spawned}");
}
