// PDF -> text with page markers (macOS only, no installs needed).
// Uses the PDF's own text layer; pages with little or no text (scanned
// Office actions, responses, drawings) are OCR'd with Apple's Vision framework.
//
// Usage: swift pdf_to_text.swift "<input.pdf>" "<output.txt>"
// Output format:
//   ===== PAGE 1 =====            (text layer)
//   ===== PAGE 2 (OCR) =====      (OCR'd page: check spelling of numbers/quotes)
import Foundation
import PDFKit
import Vision
import AppKit

let args = CommandLine.arguments
guard args.count == 3 else {
    FileHandle.standardError.write("Usage: swift pdf_to_text.swift <input.pdf> <output.txt>\n".data(using: .utf8)!)
    exit(2)
}
let inURL = URL(fileURLWithPath: args[1])
let outURL = URL(fileURLWithPath: args[2])

guard let doc = PDFDocument(url: inURL) else {
    FileHandle.standardError.write("Cannot open PDF: \(args[1])\n".data(using: .utf8)!)
    exit(1)
}

func ocr(_ page: PDFPage) -> String {
    let box = page.bounds(for: .mediaBox)
    let scale: CGFloat = 3.0  // ~216 dpi
    let size = CGSize(width: box.width * scale, height: box.height * scale)
    let img = page.thumbnail(of: size, for: .mediaBox)
    guard let tiff = img.tiffRepresentation,
          let rep = NSBitmapImageRep(data: tiff),
          let cg = rep.cgImage else { return "" }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = true
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    try? handler.perform([req])
    let obs = (req.results ?? [])
    // Vision returns top-to-bottom-ish order; sort by y (desc) then x for stable reading order.
    let sorted = obs.sorted {
        let a = $0.boundingBox, b = $1.boundingBox
        if abs(a.midY - b.midY) > 0.01 { return a.midY > b.midY }
        return a.minX < b.minX
    }
    return sorted.compactMap { $0.topCandidates(1).first?.string }.joined(separator: "\n")
}

var out = ""
var ocrPages = 0
for i in 0..<doc.pageCount {
    guard let page = doc.page(at: i) else { continue }
    let text = (page.string ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
    if text.count >= 80 {
        out += "===== PAGE \(i + 1) =====\n\(text)\n\n"
    } else {
        let o = ocr(page)
        ocrPages += 1
        out += "===== PAGE \(i + 1) (OCR) =====\n\(o.isEmpty ? text : o)\n\n"
    }
}
do {
    try out.write(to: outURL, atomically: true, encoding: .utf8)
} catch {
    FileHandle.standardError.write("Cannot write \(args[2]): \(error)\n".data(using: .utf8)!)
    exit(1)
}
print("OK \(doc.pageCount) pages (\(ocrPages) OCR) -> \(args[2])")
