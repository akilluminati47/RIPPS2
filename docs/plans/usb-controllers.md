# USB controllers beyond the pad: how they show themselves, and what RIPPS2 reads

Status: research for RIPPS2 build 174 (2026-12-20), started by Davor000's HORI Fighting Stick Alpha. Covers fight sticks
and leverless boxes, wheels, pedals and shifters, flight sticks, guitars, drums, turntables, dance pads and the adapters in
between. Sources, read for this: Linux `drivers/input/joystick/xpad.c`, `drivers/hid/hid-lg4ff.c`, `hid-lg.c`,
`hid-thrustmaster.c`, `hid-ids.h`; SDL `src/joystick/controller_list.h`, `SDL_joystick.c` and its HIDAPI drivers for PS3,
PS4, PS5 and Switch. Byte numbers below count from the report's first byte, a report ID included.

RIPPS2 has two USB pad drivers: the menu's (`modules/ds34usb/iop/ds34usb.c`, two ports, Set Up A USB Pad's learning) and
PADEMU's in games (`modules/pademu/ds34usb.c`, four ports). Both decode the Sony pads themselves and read everything else
through a `.pad` profile (format 1, `pad-spec.md`).

## The ways a controller shows itself

| Protocol | Interface (class/sub/proto) | Who uses it | What it wants first | Its input |
|---|---|---|---|---|
| HID | 03/00/00 | PS3, PS4, PS5 and Switch modes of sticks, wheels, flight sticks, dance pads; D-input pads | nothing, mostly (see the Switch Pro and Logitech below) | a report as its descriptor says; RIPPS2 learns its bytes |
| Xbox 360 (XInput) | FF/5D/01 | 360 pads, PC modes of fight sticks and wheels, 360 guitars, drums, dance pads | a vendor read: C1 01, value 0100, index 0, 20 bytes (some third-party ones, HORI's among them, send nothing until asked) | 20 bytes, type 0 (`00 14`): d-pad/START/BACK/L3/R3 in byte 2, LB RB guide A B X Y in 3, LT 4, RT 5, sticks LE16 signed from 6 |
| Xbox 360 wireless receiver | FF/5D/81 per pad (FF/5D/82 its headset) | wireless 360 pads, the Wireless Racing Wheel, wireless guitars and drums | `08 00 0F C0` and zeros (12 bytes): each pad says whether it is there | byte 1 = 1: a pad's state, its 360 report from byte 4; `08 80` / `08 00`: a pad came or went |
| Xbox One / Series (GIP) | FF/47/D0 | One and Series pads, their fight sticks and wheels, 8BitDo in X mode | power-on `05 20 00 01 00`, then LED and "auth done" for all; extras per pad (below); a sequence number in byte 2 | packets of kind 0x20 (buttons in 4 and 5, triggers 10 bits, sticks LE16 from 10); 0x03 keep-alive, 0x07 guide |
| Original Xbox (XID) | 58/42/00 | OG pads through an adapter, OG arcade sticks and dance pads, GP2040-CE in OG Xbox mode | nothing | 20 bytes: d-pad/START/BACK/L3/R3 in byte 2; A B X Y black white LT RT a byte each from 4; sticks LE16 signed from 12, up positive |
| Boot keyboard | 03/01/01 | leverless boxes in keyboard mode | nothing | key codes, 8 bytes |

GIP extras, as xpad sends them now (in this order): HORI's HORIPAD ONE (0F0D:0067) and PDP's Titanfall 2 pad (0E6F:0165)
an identity acknowledgement before anything else; the One S and Elite 2 (045E:02EA, 0B00) a second power packet
`05 20 00 0F 06`; every pad LED on `0A 20 00 03 00 01 14` and auth done `06 20 00 02 01 00`; some PowerA pads (24C6:541A,
542A, 543A) a rumble start and stop. xpad also sends the Elite 2 a packet for its paddles (`4D 10 01 02 07 00`), not
needed for the buttons RIPPS2 reads.

A 360 pad also reports its LED (`01 03 0N`) and rumble state (`03 03 0N`); read as input, `01 03 0E` is the d-pad held.

## Fight sticks and leverless boxes

- Most current sticks have a mode switch: PS4, PS5 and PC (XInput); older ones PS3 and Switch. Vendors: HORI (0F0D),
  Mad Catz (0738, 1BAD), PDP and Victrix (0E6F), Razer (1532), Qanba (2C22), 8BitDo (2DC8), PowerA (20D6, 24C6). The
  HORI Alpha is 0F0D:011C in PS4 mode, 0184 in PS5 mode and 011E in PC mode in SDL's list; Davor000's reports 01FB in PC
  mode, a later revision.
- A stick with a headset jack puts its audio interfaces (class 01) before the pad. So do the DualSense and most PS4 and PS5
  licensed controllers.
- PS4 mode reports as a DualShock 4 (report 1): sticks in 1-4, the hat in byte 5's low nibble with square, cross,
  circle and triangle in its high nibble, L1 R1 L2 R2 SHARE OPTIONS L3 R3 in byte 6, PS and the touchpad in 7 (with a
  counter), L2 and R2 analog in 8 and 9. PS5 mode as a DualSense: sticks 1-4, L2 R2 in 5 and 6, a counter in 7, the hat
  and face buttons in 8 as the DS4's byte 5, then the DS4's byte 6 in 9. At rest the two tell themselves apart: a DS4's
  byte 5 low nibble is 8 and its byte 8 is 0; a DualSense's byte 8 low nibble is 8 and its byte 5 is 0.
- PS3 mode, Switch mode (HORI Pokken, PowerA and PDP Switch pads) and most D-input pads share one layout: byte 0 square
  cross circle triangle L1 R1 L2 R2 (Switch: Y B A X L R ZL ZR), byte 1 SELECT START L3 R3 PS (minus plus LS RS home
  capture), the hat in byte 2, sticks 3-6; PS3 ones add a pressure byte per button from 7.
- SDL asks a third-party PlayStation-style device feature report 3: byte 2 0x26 is PS3-style, 0x27 PS4, 0x28 PS5, and
  byte 5 says what it is (0 pad, 1 guitar, 2 drums, 4 dance pad, 6 wheel, 7 arcade stick, 8 flight stick).
- GP2040-CE boards (and many leverless boxes on it) switch between XInput, Switch, PS3 (D-input), PS4, keyboard and
  original Xbox at boot. All but keyboard are read by RIPPS2 after build 174.
- All of these learn on Set Up A USB Pad: their buttons are bits and their sticks whole bytes.

## Wheels, pedals and shifters

- **Logitech** (046D). The G25, G27, Driving Force GT and G29 (PS3 position) start in a compatibility mode, C294 (Driving
  Force EX): steering 10 bits from bit 0, not byte aligned; buttons bits 10-21; the hat in byte 4's low nibble; gas in
  byte 5, brake in byte 6, both 0xFF released. The Driving Force Pro (C298) has 14-bit steering from bit 0. A PC driver
  switches a wheel to its own mode with output reports of 7 bytes: `F8 0A 00..` then `F8 09 0N 01 00 00 00` (N: 0 DF-EX,
  1 DFP, 2 G25, 3 DFGT, 4 G27, 5 G29), and sets the range with `F8 81 LL HH 00 00 00`. The G920 is a GIP device (C261,
  then C262 once switched). Native modes pack their axes too.
- **Thrustmaster** (044F): wheels start as a generic wheel, 044F:B65D, until a PC driver asks the model (control read
  C1 49, value 0, 16 bytes; the model at offset 6) and switches it (control write 41 53, value 0006 T150, 0005 T300,
  0002 T500), after five interrupt setup packets.
- **Fanatec** (0EB7) wheels and pedals: HID.
- The PS2 itself knew Logitech wheels: Gran Turismo 3 and 4 and others load their own USB driver for them. USB gives a
  device to one driver only, so a wheel with a `.pad` is PADEMU's, and the game's own wheel support never sees it. A
  wheel a game supports should have no `.pad`.
- What format 1 cannot say: steering that is not byte aligned (Logitech compatibility and native modes); a pedal that
  rests at 0xFF read as a button (`a<byte>` is pressed at 0x80 and over, so it reads held); combined pedals on one axis.
  Pedals as stick axes (`a6-`) work. Learning takes a pedal for a stick only if it rests near the middle, and for L2/R2
  only if it rests low, so a pedal resting at 0xFF is learned by neither.

## Flight sticks

- Logitech Extreme 3D Pro (046D:C215): X and Y 10 bits each, packed; twist and throttle a byte each; a hat. X and Y need
  bit fields (format 2 below).
- Thrustmaster T.16000M, Warthog and most newer sticks: 16-bit axes, byte aligned. The high byte works as a format 1 axis
  (`a<high byte>`), unsigned.

## Guitars, drums, turntables, dance pads

- PS3: Guitar Hero guitar 12BA:0100 and Rock Band guitar 12BA:0200 (PADEMU decodes both in games); Guitar Hero drums
  12BA:0120, Rock Band drums 0210, DJ Hero turntable 0140, the Rock Band 3 MIDI Pro Adapters 0218 and others, the keyboard
  2330, Guitar Hero Live 074B. Wii Rock Band instruments (1BAD) speak the same. All use the PS3 layout above (pads and
  frets as face buttons), so they learn on the screen. Until build 174 the screen refused every 12BA and 054C device it
  did not decode itself.
- Xbox 360: guitars, drums and dance pads are XInput devices (wired or through the receiver) with the pad's report; the
  Xbox layout maps frets and pads to face buttons and shoulders.
- Dance pads: OG Xbox ones (Mad Catz Beat Pad 0738:4540 and others) are XID; HID ones learn. A dance pad presses
  opposite arrows together; the DualShock 2 report carries that as it is.

## What RIPPS2 reads after build 174

| Device | Menu (Set Up A USB Pad) | Games (PADEMU) |
|---|---|---|
| DualShock 3 and 4, ShanWan PS3 clone | its own decoder | its own decoder |
| PS3 guitars (12BA:0100, 0200) | set up like any pad (174) | its own decoder |
| DualSense, DualSense Edge, PS3 drums, DJ Hero, PS Classic pad | set up like any pad (174; a DualSense build decodes the DualSense itself) | by its `.pad` (174) |
| HID pads, sticks, wheels in compatibility mode | learned; a pad behind a headset jack found (174) | by its `.pad` |
| Xbox 360 (XInput) | set up by itself; asked, ring lit (174) | by its `.pad`; asked, ring lit (174) |
| Xbox 360 wireless receiver | set up by itself, its first pad (174) | by its `.pad` (174) |
| Original Xbox (XID) | set up by itself (174) | by its `.pad` (174) |
| Xbox One / Series (GIP) | set up by itself; started as xpad starts it (174) | by its `.pad`; started the same (174) |
| Boot keyboard | named, not taken | not taken |

## Left for later, most worth first

1. **Layouts by report, as for Xbox pads.** A PS4-style, PS5-style or PS3/Switch-style report could come set up the way
   XInput pads do (the signatures above, or SDL's feature report 3). The screen then needs a way to learn by hand instead,
   and that is new text in every language.
2. **`.pad` format 2: bit fields.** An axis read from any bit with a width of 8 to 16 (Logitech wheels, the Switch Pro
   pad's 12-bit sticks, the Extreme 3D Pro), an axis-button pressed below half (pedals resting at 0xFF), and 16-bit axes
   in full. The packed profile keeps four spare bytes for format 2; one per axis, (bit within the byte << 4) | (width - 8),
   would carry it without moving anything. Format 1 is frozen, so this is a new number and needs deciding.
3. **Logitech native mode** (the `F8` commands), worth it once format 2 can read the result.
4. **The Switch Pro pad's handshake** (`80 02`, `80 03`, `80 02`, `80 04`, then subcommand 03 with 0x30 for full reports,
   whose sticks are 12-bit packed: format 2 again).
5. **Thrustmaster's mode switch.**
6. **Keyboard mode** (leverless boxes): key codes to buttons; format 1 reserves `generic_keyboard.pad`.
7. **Learning a 16-bit trigger or pedal** may take its low byte when both bytes swing; prefer the higher of two neighbours.
8. **More than one pad through the receiver** (each is its own interface; RIPPS2 reads the first).
9. **Rumble for Xbox 360 pads** in games (`00 08 00 <strong> <weak> 00 00 00`): format 1's `rumble` knows only `ds3` and
   `ds4`, and a reader refuses a value it does not know, so this needs a key older readers skip.
