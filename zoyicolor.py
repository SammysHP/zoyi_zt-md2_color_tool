#!/usr/bin/env python3

# MIT License
# Copyright (c) 2025 Sven Greiner
# See README for details

import argparse
import serial
import serial.tools.list_ports
import struct
import sys

class ZoyiDevice:
    def __init__(self):
        self.ser = serial.Serial()
        self.ser.baudrate = 12000000
        self.ser.timeout = 1
        self.connect()

    def is_connected(self):
        return self.ser.is_open

    def connect(self):
        if self.is_connected():
            return True

        port = self.find_device()
        if port is None:
            return False

        self.ser.port = port
        self.ser.open()

        return True

    def disconnect(self):
        self.ser.close()

    def find_device(self):
        for p in serial.tools.list_ports.comports():
            if [p.vid, p.pid] in [[0x0483, 0x5740], [0x1A86, 0x5723], [0x2E3C, 0x5760], [0x19F5, 0x5740]]:
                return p.device
        return None

    def read(self, readnum):
        return self.ser.read(readnum)

    def send(self, out, readnum):
        self.ser.write(out)
        return self.ser.read(readnum)

    def reset_colors(self):
        return bool(self.send([85, 170, 1, 17, 13, 10], 40))

    def read_colors(self):
        res = self.send([85, 170, 1, 7, 13, 10], 40)

        if len(res) != 40:
            return None

        colors = struct.unpack('<4B17H2B', res)

        return {
            'fg_freq': colors[4],
            'fg_amp':  colors[5],
            'fg_func': colors[6],
            'fg_para': colors[7],
            'fg_unit': colors[8],
            'fg_rs':   colors[9],
            'fg_qd':   colors[10],
            'bg_disp': colors[11],
            'bg_freq': colors[12],
            'bg_amp':  colors[13],
            'bg_func': colors[14],
            'bg_rs':   colors[15],
            'bg_qd':   colors[16],
            'fg_type': colors[17],
            'bg_type': colors[18],
            'fg_bat':  colors[19],
            'bg_bat':  colors[20],
        }

    def write_color(self, colors):
        out = struct.pack(
            '<4B17H2B',
            85, 170, 35, 8,
            colors['fg_freq'],
            colors['fg_amp'],
            colors['fg_func'],
            colors['fg_para'],
            colors['fg_unit'],
            colors['fg_rs'],
            colors['fg_qd'],
            colors['bg_disp'],
            colors['bg_freq'],
            colors['bg_amp'],
            colors['bg_func'],
            colors['bg_rs'],
            colors['bg_qd'],
            colors['fg_type'],
            colors['bg_type'],
            colors['fg_bat'],
            colors['bg_bat'],
            13, 10)

        self.send(out, 40)

def decode_color(color):
    return '{:06X}'.format((color & 0xF800) << 8 | (color & 0x07E0) << 5 | (color & 0x001F) << 3)

def encode_color(color):
    c = int(color, 16)
    return (c & 0xF80000) >> 8 | (c & 0xFC00) >> 5 | (c & 0xF8) >> 3

def print_colors(colors):
    for k, v in colors.items():
        print('{0: <7} = {1}'.format(k, decode_color(v)))

if __name__ == '__main__':
    supported_colors = [
        'fg_freq', 'fg_amp', 'fg_func', 'fg_para', 'fg_unit', 'fg_rs', 'fg_qd',
        'bg_disp', 'bg_freq', 'bg_amp', 'bg_func', 'bg_rs', 'bg_qd', 'fg_type',
        'bg_type', 'fg_bat', 'bg_bat',
    ]

    arg_parser = argparse.ArgumentParser(
        description='Configure display colors of the Zoyi ZT-MD2.')
    arg_parser.add_argument(
        '--dump',
        action='store_true',
        help='Show current colors')
    arg_parser.add_argument(
        '--reset',
        action='store_true',
        help='Reset to default colors')
    for color in supported_colors:
        arg_parser.add_argument(
            f'--{color}',
            metavar='COLOR',
            help=f'Set {color} color')

    args = arg_parser.parse_args()

    if len(sys.argv) == 1:
        args.dump = True

    device = ZoyiDevice()

    if not device.is_connected():
        sys.exit('Failed to connect to device')

    colors = device.read_colors()

    if colors is None:
        sys.exit('Failed to read colors from device')

    if args.dump:
        print_colors(colors)
        sys.exit()

    if args.reset:
        device.reset_colors()
        sys.exit()

    update_required = False
    for color in supported_colors:
        value = getattr(args, color, None)
        if value is not None:
            colors[color] = encode_color(value)
            update_required = True

    if update_required:
        device.write_color(colors)
