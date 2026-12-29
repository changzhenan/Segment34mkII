import Toybox.Lang;

module ClearLayout {
    function scale(width as Number, perMille as Number) as Number {
        return (width * perMille + 500) / 1000;
    }

    // Adjacent columns share the same rounded edge even when the span is odd.
    function boundary(span as Number, digits as Number, total as Number) as Number {
        return total > 0 ? span * digits / total : 0;
    }

    function barPixels(height as Number, percent as Number) as Number {
        if(percent <= 0) { return 0; }
        return percent >= 100 ? height : height * percent / 100;
    }
}

(:test)
function testClearLayout(logger as Toybox.Test.Logger) as Boolean {
    var span = ClearLayout.scale(260, 669);
    Toybox.Test.assertEqual(span, 174);
    Toybox.Test.assertEqual(ClearLayout.boundary(span, 3, 9), 58);
    Toybox.Test.assertEqual(ClearLayout.boundary(span, 6, 9), 116);
    Toybox.Test.assertEqual(ClearLayout.boundary(span, 13, 13), span);
    Toybox.Test.assertEqual(ClearLayout.boundary(span, 0, 0), 0);
    Toybox.Test.assertEqual(ClearLayout.barPixels(60, -1), 0);
    Toybox.Test.assertEqual(ClearLayout.barPixels(60, 50), 30);
    Toybox.Test.assertEqual(ClearLayout.barPixels(60, 178), 60);
    return true;
}
