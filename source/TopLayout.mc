import Toybox.Lang;

module TopLayout {
    const LARGE = 3;
    const HIDDEN = -2;

    // Keep labels closer to the center than values along the circular edge.
    function offset(width as Number, label as Boolean, single as Boolean) as Number {
        if(single) { return 0; }
        return width * (label ? 125 : 160) / 1000;
    }

    function span(width as Number, label as Boolean, single as Boolean) as Number {
        var cell = width * (label ? 22 : 29) / 100;
        return single ? cell * 2 : cell;
    }

    function caption(label as String) as String {
        var last = label.length() - 1;
        if(last >= 0 and ":".equals(label.substring(last, last + 1))) {
            return label.substring(0, last) as String;
        }
        return label;
    }
}

(:test)
function testTopLayout(logger as Toybox.Test.Logger) as Boolean {
    Toybox.Test.assertEqual(TopLayout.caption("S RISE:"), "S RISE");
    Toybox.Test.assertEqual(TopLayout.caption(""), "");
    Toybox.Test.assertEqual(TopLayout.caption("CGM"), "CGM");
    Toybox.Test.assertEqual(TopLayout.offset(260, false, true), 0);
    Toybox.Test.assertEqual(TopLayout.offset(260, false, false), 41);
    Toybox.Test.assertEqual(TopLayout.span(260, false, false), 75);
    Toybox.Test.assertEqual(TopLayout.span(260, true, false), 57);
    Toybox.Test.assertEqual(TopLayout.span(260, false, true), 150);
    return true;
}
