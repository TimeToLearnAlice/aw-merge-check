// One app, four ways to start late. The mode is the app's own name.
import AppKit
let mode = ProcessInfo.processInfo.processName
final class D: NSObject, NSApplicationDelegate {
  var w: NSWindow!
  var woke = false
  func show(_ t: String) {
    if w != nil { w.close() }
    w = NSWindow(contentRect: NSRect(x: 200, y: 200, width: 500, height: 300), styleMask: [.titled, .closable], backing: .buffered, defer: false)
    w.isReleasedWhenClosed = false
    w.title = t; w.makeKeyAndOrderFront(nil); if mode != "Hang" { NSApp.activate(ignoringOtherApps: true) }
  }
  func applicationWillFinishLaunching(_ n: Notification) { if mode == "SlowStart" { Thread.sleep(forTimeInterval: 4) }; if mode == "StartLong" { Thread.sleep(forTimeInterval: 12) } }
  // Busy at the moment it comes to the front, every time.
  func applicationDidBecomeActive(_ n: Notification) {
    if !woke && mode.hasPrefix("Busy") { woke = true; Thread.sleep(forTimeInterval: mode == "BusyLong" ? 9 : 4) }
  }
  func applicationDidFinishLaunching(_ n: Notification) {
    switch mode {
    case "LateWindow": DispatchQueue.main.asyncAfter(deadline: .now() + 4) { self.show("LateWindow main") }
    case "LateRegular": DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) { NSApp.setActivationPolicy(.regular); self.show("LateRegular main") }
    case "Splash": show("Splash loading"); DispatchQueue.main.asyncAfter(deadline: .now() + 4) { self.show("Splash main") }
    // Shows its window and is then busy, as a game or a big program is while it loads.
    case "Loading", "LoadLong":
      show(mode + " main")
      DispatchQueue.main.asyncAfter(deadline: .now() + 0.05) { Thread.sleep(forTimeInterval: mode == "Loading" ? 4 : 12) }
    // Runs in the background, then freezes for 5 s; somebody switches to it meanwhile.
    case "Hang":
      show(mode + " main")
      DispatchQueue.main.asyncAfter(deadline: .now() + 2) { Thread.sleep(forTimeInterval: 5) }
    default: show(mode + " main")
    }
  }
}
let d = D(); NSApplication.shared.delegate = d
NSApp.setActivationPolicy(mode == "LateRegular" ? .accessory : .regular)
NSApp.run()
