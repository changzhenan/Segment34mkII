import Toybox.Lang;

module TopLayout {
    const LARGE = 3;
    const ROWS = 4;
    const HIDDEN = -2;

    // Three centered rows above the clock. The chord widens towards the equator.
    function rowCenter(clockTop as Number, row as Number) as Number {
        return clockTop * (5 + 4 * row) / 16 + 1;
    }

    function rowWidth(width as Number, row as Number) as Number {
        return width * (row == 0 ? 27 : (row == 1 ? 55 : 70)) / 100;
    }

    // The MkII LED fonts encode the upward and downward arrows as a and e.
    function sunValue(time as String, rising as Boolean) as String {
        return time.length() == 0 ? "--" : (rising ? "a" : "e") + time;
    }

    // Keep labels closer to the center than values along the circular edge.
    function offset(width as Number, label as Boolean, single as Boolean) as Number {
        if(single) { return 0; }
        return width * (label ? 125 : 160) / 1000;
    }

    function span(width as Number, label as Boolean, single as Boolean) as Number {
        var cell = width * (label ? 22 : 29) / 100;
        return single ? cell * 2 : cell;
    }

    function weather(temp as String, wind as String, rain as String) as String {
        var line = temp;
        if (wind.length() != 0) { line += (line.length() == 0 ? "" : " ") + wind; }
        if (rain.length() != 0) { line += (line.length() == 0 ? "" : " ") + rain; }
        return line;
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
    Toybox.Test.assertEqual(TopLayout.sunValue("06:28", true), "a06:28");
    Toybox.Test.assertEqual(TopLayout.sunValue("17:46", false), "e17:46");
    Toybox.Test.assertEqual(TopLayout.sunValue("", true), "--");
    for(var row = 0; row < 3; row++) {
        Toybox.Test.assertEqual(TopLayout.rowCenter(76, row), 24 + 19 * row);
    }
    Toybox.Test.assertEqual(TopLayout.rowWidth(260, 0), 70);
    Toybox.Test.assertEqual(TopLayout.rowWidth(260, 1), 143);
    Toybox.Test.assertEqual(TopLayout.rowWidth(260, 2), 182);
    Toybox.Test.assertEqual(TopLayout.caption("S RISE:"), "S RISE");
    Toybox.Test.assertEqual(TopLayout.caption(""), "");
    Toybox.Test.assertEqual(TopLayout.caption("CGM"), "CGM");
    Toybox.Test.assertEqual(TopLayout.offset(260, false, true), 0);
    Toybox.Test.assertEqual(TopLayout.offset(260, false, false), 41);
    Toybox.Test.assertEqual(TopLayout.span(260, false, false), 75);
    Toybox.Test.assertEqual(TopLayout.span(260, true, false), 57);
    Toybox.Test.assertEqual(TopLayout.span(260, false, true), 150);
    Toybox.Test.assertEqual(TopLayout.weather("-18C", "g12", "100%"), "-18C g12 100%");
    Toybox.Test.assertEqual(TopLayout.weather("", "", "50%"), "50%");
    Toybox.Test.assertEqual(TopLayout.weather("3C", "", ""), "3C");
    return true;
}
