import XCTest
final class Swipe: XCTestCase {
  func testSwipe() {
    let s = XCUIApplication(bundleIdentifier: "com.apple.springboard")   // Safari never goes idle with the hall running, and the test would wait for that
    func drag(_ a: CGFloat, _ b: CGFloat, _ v: XCUIGestureVelocity) {
      s.coordinate(withNormalizedOffset: CGVector(dx: 0.93, dy: a)).press(forDuration: 0.02, thenDragTo: s.coordinate(withNormalizedOffset: CGVector(dx: 0.93, dy: b)), withVelocity: v, thenHoldForDuration: 0)
    }
    s.coordinate(withNormalizedOffset: CGVector(dx: 0.905, dy: 0.71)).tap(); sleep(2)   // Safari's own tip, first run only
    drag(0.75, 0.45, .slow); usleep(700000)
    drag(0.80, 0.25, .fast); sleep(2)
    drag(0.80, 0.25, .fast); sleep(2)
    drag(0.35, 0.80, .fast); usleep(700000)
    drag(0.30, 0.85, .fast); usleep(700000)
    drag(0.30, 0.85, .fast); usleep(700000)
    drag(0.30, 0.85, .slow); sleep(3)
  }
}
