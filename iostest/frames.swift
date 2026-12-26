import AVFoundation
import AppKit
// frames.swift video outdir : the moments where the picture changes, as small jpegs in time order
let v = AVURLAsset(url: URL(fileURLWithPath: CommandLine.arguments[1])), out = CommandLine.arguments[2]
let g = AVAssetImageGenerator(asset: v); g.requestedTimeToleranceBefore = .zero; g.requestedTimeToleranceAfter = .zero; g.maximumSize = CGSize(width: 300, height: 660)
let d = CMTimeGetSeconds(v.duration); print("LENGTH", d)
var t = 0.0, n = 0
while t < d { if let c = try? g.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) {
  let b = NSBitmapImageRep(cgImage: c); try? b.representation(using: .jpeg, properties: [.compressionFactor: 0.55])!.write(to: URL(fileURLWithPath: String(format: "%@/%05d.jpg", out, Int(t * 100)))); n += 1 }
  t += 0.066 }
print("FRAMES", n)
