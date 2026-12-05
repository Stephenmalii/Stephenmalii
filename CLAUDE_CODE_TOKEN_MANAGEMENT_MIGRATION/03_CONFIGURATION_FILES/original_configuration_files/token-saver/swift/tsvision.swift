// tsvision — Apple-framework helper for token-saver (macOS 13+).
//   tsvision ocr   <image>                 -> JSON [{text,x,y,w,h,conf}] (fractions, top-left origin)
//   tsvision faces <image>                 -> JSON {faces:[{x,y,w,h}], people:[{x,y,w,h}]}
//   tsvision pdf   <file.pdf> <outdir> <maxWidthPx>
//                                          -> renders each page to outdir/page_NNN.png and writes
//                                             outdir/text.txt (embedded text layer, if any); prints JSON
//   tsvision bmp   <image> <width|0> <out.bmp>  -> 24-bit top-down BMP (exact RGB for pure-Python analysis)
// Build: swiftc -O tsvision.swift -o build/tsvision
import AppKit
import Foundation
import PDFKit
import Vision

func fail(_ msg: String) -> Never {
    FileHandle.standardError.write((msg + "\n").data(using: .utf8)!)
    exit(1)
}

func emit(_ obj: Any) {
    let data = try! JSONSerialization.data(withJSONObject: obj, options: [])
    FileHandle.standardOutput.write(data)
    FileHandle.standardOutput.write("\n".data(using: .utf8)!)
}

func cgImage(_ path: String) -> CGImage {
    guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil),
          let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else { fail("cannot open image \(path)") }
    return img
}

// Vision boxes are normalised with a bottom-left origin; flip to top-left.
func box(_ r: CGRect) -> [String: Double] {
    ["x": Double(r.minX), "y": Double(1 - r.maxY), "w": Double(r.width), "h": Double(r.height)]
}

let args = CommandLine.arguments
guard args.count >= 3 else { fail("usage: tsvision ocr|faces|pdf|bmp ...") }

switch args[1] {
case "ocr":
    let img = cgImage(args[2])
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = true
    // Very tall pages: tell Vision the smallest text is small relative to the image.
    req.minimumTextHeight = Float(min(0.03, 10.0 / Double(img.height)))
    try? VNImageRequestHandler(cgImage: img, options: [:]).perform([req])
    let lines: [[String: Any]] = (req.results ?? []).compactMap { obs in
        guard let top = obs.topCandidates(1).first else { return nil }
        var d: [String: Any] = box(obs.boundingBox)
        d["text"] = top.string
        d["conf"] = Double(top.confidence)
        return d
    }
    emit(lines)

case "faces":
    let img = cgImage(args[2])
    let f = VNDetectFaceRectanglesRequest()
    let p = VNDetectHumanRectanglesRequest()
    try? VNImageRequestHandler(cgImage: img, options: [:]).perform([f, p])
    emit(["faces": (f.results ?? []).map { box($0.boundingBox) },
          "people": (p.results ?? []).map { box($0.boundingBox) }])

case "pdf":
    guard args.count >= 5, let doc = PDFDocument(url: URL(fileURLWithPath: args[2])) else { fail("cannot open pdf") }
    let out = args[3], maxW = Double(args[4]) ?? 1600
    try? FileManager.default.createDirectory(atPath: out, withIntermediateDirectories: true)
    var pages: [[String: Any]] = []
    var text = ""
    for i in 0..<doc.pageCount {
        guard let page = doc.page(at: i) else { continue }
        let b = page.bounds(for: .mediaBox)
        let scale = min(maxW / Double(b.width), 4.0)
        let w = Int(Double(b.width) * scale), h = Int(Double(b.height) * scale)
        guard let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                                  space: CGColorSpaceCreateDeviceRGB(),
                                  bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { continue }
        ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
        ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
        ctx.scaleBy(x: CGFloat(scale), y: CGFloat(scale))
        page.draw(with: .mediaBox, to: ctx)
        let file = String(format: "%@/page_%03d.png", out, i + 1)
        let rep = NSBitmapImageRep(cgImage: ctx.makeImage()!)
        try? rep.representation(using: .png, properties: [:])?.write(to: URL(fileURLWithPath: file))
        pages.append(["file": file, "w": w, "h": h])
        text += (page.string ?? "") + "\n"
    }
    try? text.write(toFile: out + "/text.txt", atomically: true, encoding: .utf8)
    let result: [String: Any] = ["pages": pages, "textChars": text.trimmingCharacters(in: .whitespacesAndNewlines).count]
    emit(result)

case "bmp":
    guard args.count >= 5 else { fail("usage: tsvision bmp <image> <width|0> <out.bmp>") }
    let img = cgImage(args[2])
    let want = Int(args[3]) ?? 0
    let w = want > 0 ? want : img.width
    let h = max(1, Int((Double(img.height) * Double(w) / Double(img.width)).rounded()))
    var buf = [UInt8](repeating: 255, count: w * h * 4)
    let ok: Bool = buf.withUnsafeMutableBytes { raw in
        guard let ctx = CGContext(data: raw.baseAddress, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                                  space: CGColorSpaceCreateDeviceRGB(),
                                  bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { return false }
        ctx.interpolationQuality = .high
        ctx.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
        return true
    }
    if !ok { fail("cannot draw image") }
    // CGContext memory is top row first; write a top-down BMP (negative height), BGR order.
    let stride = (w * 3 + 3) & ~3
    var data = Data(capacity: 54 + stride * h)
    func u32(_ v: UInt32) { withUnsafeBytes(of: v.littleEndian) { data.append(contentsOf: $0) } }
    func u16(_ v: UInt16) { withUnsafeBytes(of: v.littleEndian) { data.append(contentsOf: $0) } }
    data.append(contentsOf: [0x42, 0x4D]); u32(UInt32(54 + stride * h)); u32(0); u32(54)
    u32(40); u32(UInt32(w)); u32(UInt32(bitPattern: Int32(-h))); u16(1); u16(24); u32(0)
    u32(UInt32(stride * h)); u32(2835); u32(2835); u32(0); u32(0)
    var row = [UInt8](repeating: 0, count: stride)
    for y in 0..<h {
        for x in 0..<w {
            let s = (y * w + x) * 4
            row[x * 3] = buf[s + 2]; row[x * 3 + 1] = buf[s + 1]; row[x * 3 + 2] = buf[s]
        }
        data.append(contentsOf: row)
    }
    try? data.write(to: URL(fileURLWithPath: args[4]))
    print(args[4])

default:
    fail("unknown command \(args[1])")
}
