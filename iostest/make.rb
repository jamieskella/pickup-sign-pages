require 'xcodeproj'
p = Xcodeproj::Project.new('T.xcodeproj')
a = p.new_target(:application, 'Host', :ios, '26.0'); u = p.new_target(:ui_test_bundle, 'UI', :ios, '26.0'); u.add_dependency(a)
a.add_file_references([p.new_file('App/App.swift')]); u.add_file_references([p.new_file('UI/Swipe.swift')])
[a, u].each { |t| t.build_configurations.each { |c| c.build_settings.merge!('GENERATE_INFOPLIST_FILE' => 'YES', 'SWIFT_VERSION' => '5.0', 'PRODUCT_BUNDLE_IDENTIFIER' => "x.t.#{t.name}", 'CODE_SIGNING_ALLOWED' => 'NO', 'PRODUCT_NAME' => t.name) } }
u.build_configurations.each { |c| c.build_settings['TEST_TARGET_NAME'] = 'Host' }
p.save
s = Xcodeproj::XCScheme.new; s.add_build_target(a); s.add_test_target(u); s.save_as('T.xcodeproj', 'T', true)
