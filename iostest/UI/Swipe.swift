import XCTest
final class Swipe: XCTestCase {
  func testSwipe() {
    let s = XCUIApplication(bundleIdentifier: "com.apple.mobilesafari"); s.activate(); sleep(3)
    func drag(_ a: CGFloat, _ b: CGFloat, _ v: XCUIGestureVelocity) {
      s.coordinate(withNormalizedOffset: CGVector(dx: 0.93, dy: a)).press(forDuration: 0.02, thenDragTo: s.coordinate(withNormalizedOffset: CGVector(dx: 0.93, dy: b)), withVelocity: v, thenHoldForDuration: 0)
    }
    drag(0.75, 0.45, .slow); sleep(1)
    drag(0.80, 0.25, .fast); sleep(2)
    drag(0.80, 0.25, .fast); sleep(2)
    drag(0.35, 0.80, .fast); sleep(1)
    drag(0.30, 0.85, .fast); sleep(1)
    drag(0.30, 0.85, .fast); sleep(1)
    drag(0.30, 0.85, .slow); sleep(3)
  }
}
