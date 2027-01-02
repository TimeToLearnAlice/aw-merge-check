import Cocoa
// Prints the windows on screen that belong to a watcher, or "ax" = is this process trusted
if CommandLine.arguments.contains("ax") { print("trusted:", AXIsProcessTrusted()); exit(0) }
let l = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as? [[String: Any]] ?? []
for w in l { let o = w["kCGWindowOwnerName"] as? String ?? "?"; let p = w["kCGWindowOwnerPID"] as? Int ?? 0; let b = w["kCGWindowBounds"] as? [String: Any] ?? [:]
  if CommandLine.arguments.contains("all") || o.lowercased().contains("watcher") || o.lowercased().contains("python") { print("\(o) pid=\(p) \(b["Width"] ?? 0)x\(b["Height"] ?? 0)") } }
