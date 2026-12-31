// Who is in front, five times a second, without asking the app itself anything.
import AppKit
setbuf(stdout, nil)
Timer.scheduledTimer(withTimeInterval: 0.2, repeats: true) { _ in
  let f = NSWorkspace.shared.frontmostApplication?.localizedName ?? "-"
  let l = CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] ?? []
  let top = l.first { ($0[kCGWindowLayer as String] as? Int) == 0 }
  print("\(Date().timeIntervalSince1970)\t\(f)\t\(top?[kCGWindowOwnerName as String] as? String ?? "-")\t\(top?[kCGWindowName as String] as? String ?? "?")")
}
RunLoop.main.run()
