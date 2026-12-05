// tssnap — render a page with macOS's built-in WebKit, no browser window or pane.
//   tssnap <url-or-html-file> <out.png> <viewportWidth> <report.js>
// Writes a full-page PNG and prints the DOM report (JSON) from report.js.
// Build: swiftc -O tssnap.swift -o build/tssnap
import AppKit
import WebKit

let args = CommandLine.arguments
guard args.count >= 5 else {
    FileHandle.standardError.write("usage: tssnap <url|file> <out.png> <width> <report.js>\n".data(using: .utf8)!)
    exit(2)
}
let target = args[1], outPath = args[2]
let width = CGFloat(Double(args[3]) ?? 1440)
let reportJS = (try? String(contentsOfFile: args[4], encoding: .utf8)) ?? "JSON.stringify({})"
let maxHeight: CGFloat = 16000

// Capture console errors and failed resources before any page script runs.
let catcher = """
window.__tsErrs = [];
window.addEventListener('error', e => window.__tsErrs.push(e.message || ('failed to load ' + (e.target && (e.target.src || e.target.href)))), true);
const _ce = console.error; console.error = (...a) => { window.__tsErrs.push(a.join(' ')); _ce(...a) };
"""

final class Snapper: NSObject, WKNavigationDelegate {
    let web: WKWebView
    let window: NSWindow
    init(width: CGFloat) {
        let cfg = WKWebViewConfiguration()
        cfg.userContentController.addUserScript(WKUserScript(source: catcher, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        web = WKWebView(frame: NSRect(x: 0, y: 0, width: width, height: 900), configuration: cfg)
        // An off-screen window makes WebKit actually lay out and paint.
        window = NSWindow(contentRect: web.frame, styleMask: [.borderless], backing: .buffered, defer: false)
        window.contentView = web
        window.setFrameOrigin(NSPoint(x: -20000, y: -20000))
        window.orderBack(nil)
        super.init()
        web.navigationDelegate = self
    }

    func start() {
        if target.hasPrefix("http://") || target.hasPrefix("https://") || target.hasPrefix("file://") {
            web.load(URLRequest(url: URL(string: target)!))
        } else {
            let url = URL(fileURLWithPath: target)
            web.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
        }
        // Give up after 45s rather than hang.
        DispatchQueue.main.asyncAfter(deadline: .now() + 45) { self.finish(error: "timed out loading page") }
    }

    func webView(_ w: WKWebView, didFinish _: WKNavigation!) {
        // let web fonts and lazy images settle, then measure
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.2) { self.measure() }
    }

    func webView(_: WKWebView, didFail _: WKNavigation!, withError e: Error) { finish(error: e.localizedDescription) }
    func webView(_: WKWebView, didFailProvisionalNavigation _: WKNavigation!, withError e: Error) { finish(error: e.localizedDescription) }

    func measure() {
        web.evaluateJavaScript("Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0)") { h, _ in
            let height = min(maxHeight, CGFloat((h as? Double) ?? 900))
            self.window.setContentSize(NSSize(width: width, height: height))
            self.web.frame = NSRect(x: 0, y: 0, width: width, height: height)
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.8) { self.snap(height: height) }
        }
    }

    func snap(height: CGFloat) {
        let cfg = WKSnapshotConfiguration()
        cfg.rect = NSRect(x: 0, y: 0, width: width, height: height)
        cfg.snapshotWidth = NSNumber(value: Double(width))   // 1 CSS px = 1 image px, not retina 2x
        web.takeSnapshot(with: cfg) { img, err in
            if let img = img, let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff),
               let png = rep.representation(using: .png, properties: [:]) {
                try? png.write(to: URL(fileURLWithPath: outPath))
            }
            self.web.evaluateJavaScript(reportJS) { r, e in
                let json = (r as? String) ?? "{\"reportError\": \"\(e?.localizedDescription ?? "none")\"}"
                print(json)
                if let err = err { FileHandle.standardError.write("snapshot: \(err.localizedDescription)\n".data(using: .utf8)!) }
                exit(0)
            }
        }
    }

    func finish(error: String) {
        print("{\"loadError\": \"\(error.replacingOccurrences(of: "\"", with: "'"))\"}")
        exit(1)
    }
}

let app = NSApplication.shared
app.setActivationPolicy(.prohibited)
let snapper = Snapper(width: width)
snapper.start()
app.run()
