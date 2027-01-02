import Toybox.Lang;

// BMFont metrics from the two MkII MIP font families.
module BottomFont {
    function resource(style as Number, small as Boolean) as ResourceId {
        if(style == 3) { return small ? Rez.Fonts.logo13 : Rez.Fonts.logo20; }
        if(small) {
            if(style == 1) { return Rez.Fonts.led_small_readable; }
            if(style == 0) { return Rez.Fonts.led_small; }
            return Rez.Fonts.led_small_lines;
        }
        if(style == 1) { return Rez.Fonts.led_inbetween; }
        if(style == 0) { return Rez.Fonts.led; }
        return Rez.Fonts.led_lines;
    }

    function advance(small as Boolean) as Number {
        return small ? 12 : 18;
    }

    function inset(rowHeight as Number, small as Boolean) as Number {
        return (rowHeight - (small ? 13 : 20)) / 2;
    }
}

(:test)
function testBottomFont(logger as Toybox.Test.Logger) as Boolean {
    Toybox.Test.assertEqual(BottomFont.resource(0, false), Rez.Fonts.led);
    Toybox.Test.assertEqual(BottomFont.resource(1, false), Rez.Fonts.led_inbetween);
    Toybox.Test.assertEqual(BottomFont.resource(2, false), Rez.Fonts.led_lines);
    Toybox.Test.assertEqual(BottomFont.resource(0, true), Rez.Fonts.led_small);
    Toybox.Test.assertEqual(BottomFont.resource(1, true), Rez.Fonts.led_small_readable);
    Toybox.Test.assertEqual(BottomFont.resource(2, true), Rez.Fonts.led_small_lines);
    Toybox.Test.assertEqual(BottomFont.resource(99, false), Rez.Fonts.led_lines);
    Toybox.Test.assertEqual(BottomFont.resource(99, true), Rez.Fonts.led_small_lines);
    Toybox.Test.assertEqual(BottomFont.advance(false) * 5, 90);
    Toybox.Test.assertEqual(BottomFont.advance(true) * 5, 60);
    Toybox.Test.assertEqual(BottomFont.inset(20, false), 0);
    Toybox.Test.assertEqual(BottomFont.inset(20, true), 3);
    Toybox.Test.assertEqual(BottomFont.resource(3, false), Rez.Fonts.logo20);
    Toybox.Test.assertEqual(BottomFont.resource(3, true), Rez.Fonts.logo13);
    return true;
}
