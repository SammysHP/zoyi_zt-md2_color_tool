# Zoyi ZT-MD2 color tool

_Display color configuration tool for the Zoyi ZT-MD2_


## tl;dr

- Install `pySerial`
- Connect meter, make sure you have permissions to access serial devices
- `--dump` to get current colors
- `--reset` to restore default colors
- `--<color> <COLOR>` to change color, see list below


## Notes and preparation

- `pySerial` is required.
- Connect the ZT-MD2 to your computer via the USB-C port.
- Make sure you have permissions to access (USB) serial devices.
- There is only minimal error checking and almost no input validation. The serial device is selected automatically. Be careful what you do.


## How to use

Use `--dump` to see the current color configuration.
```
./zoyicolor.py --dump
```

You can change one or more colors at the same time. Use six character hex color codes without leading `#`. For example, to change the background color to red and the readout to green, run the following command:
```
./zoyicolor.py --bg_disp ff0000 --fg_para 00ff00
```

These colors can be changed:

- **`fg_freq`:** Text color of frequency (first top row indicator)
- **`fg_amp`:** Text color of amplitude (second top row indicator)
- **`fg_func`:** Text color of function (third top row indicator)
- **`fg_para`:** Text color of readout
- **`fg_unit`:** Text color of readout unit
- **`fg_rs`:** Text color of first bottom row indicator
- **`fg_qd`:** Text color of second bottom row indicator
- **`bg_disp`:** Display background color
- **`bg_freq`:** First top row indicator background color
- **`bg_amp`:** Second top row indicator background color
- **`bg_func`:** Third top row indicator background color
- **`bg_rs`:** First bottom row indicator background color
- **`bg_qd`:** Second bottom row indicator background color
- **`fg_type`:** Left icon foreground color
- **`bg_type`:** Left icon background color
- **`fg_bat`:** Battery icon foreground color
- **`bg_bat`:** Battery icon background color

If you don't like the modified colors anymore, you can restore the defaults with the `--reset` option.


## License

MIT License

Copyright (c) 2025 Sven Greiner

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
