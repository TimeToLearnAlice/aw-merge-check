// One app, four ways to start late. The mode is the app's own name.
import AppKit
let mode = ProcessInfo.processInfo.processName
final class D: NSObject, NSApplicationDelegate {
  var w: NSWindow!
  func show(_ t: String) {
    if w != nil { w.close() }
    w = NSWindow(contentRect: NSRect(x: 200, y: 200, width: 500, height: 300), styleMask: [.titled, .closable], backing: .buffered, defer: false)
    w.isReleasedWhenClosed = false
    w.title = t; w.makeKeyAndOrderFront(nil); NSApp.activate(ignoringOtherApps: true)
  }
  func applicationWillFinishLaunching(_ n: Notification) { if mode == "SlowStart" { Thread.sleep(forTimeInterval: 4) } }
  func applicationDidFinishLaunching(_ n: Notification) {
    switch mode {
    case "LateWindow": DispatchQueue.main.asyncAfter(deadline: .now() + 4) { self.show("LateWindow main") }
    case "LateRegular": DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) { NSApp.setActivationPolicy(.regular); self.show("LateRegular main") }
    case "Splash": show("Splash loading"); DispatchQueue.main.asyncAfter(deadline: .now() + 4) { self.show("Splash main") }
    // Shows its window and is then busy, as a game or a big program is while it loads.
    case "Loading", "LoadLong":
      show(mode + " main")
      DispatchQueue.main.asyncAfter(deadline: .now() + 0.05) { Thread.sleep(forTimeInterval: mode == "Loading" ? 4 : 9) }
    default: show(mode + " main")
    }
  }
}
let d = D(); NSApplication.shared.delegate = d
NSApp.setActivationPolicy(mode == "LateRegular" ? .accessory : .regular)
NSApp.run()
