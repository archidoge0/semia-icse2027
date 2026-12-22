---
name: flstudio-scripting
description: FL Studio Python scripting for MIDI controller development, piano roll manipulation, Edison audio editing, workflow automation, and FLP file parsing with PyFLP. Use for programmatic configuration, device customization, MIDI transport, macros, and save file manipulation. Covers all 427+ API functions across 14 MIDI scripting modules plus piano roll, Edison, and PyFLP contexts.
---

# FL Studio Python Scripting

Complete reference for FL Studio's Python API: MIDI controller scripting (14 modules, 427+ functions), piano roll note manipulation, Edison audio editing, and FLP file parsing with PyFLP.

## Quick Start

### Requirements
- FL Studio 20.8.4+, Python 3.6+

### Check API Version
```python
import general
print(f"API Version: {general.getVersion()}")
```

### Script Installation
Place scripts in `Shared\Python\User Scripts` folder.

---

## Three Scripting Contexts

### 1. MIDI Controller Scripting

**Purpose:** Control FL Studio through hardware MIDI controllers and send feedback to devices.
**Runs:** Continuously while FL Studio is open.
**Available modules:** transport, mixer, channels, arrangement, patterns, playlist, device, ui, general, plugins, screen, launchMapPages, utils, callbacks

**Entry points:**
```python
def OnInit():
    """Called when script starts."""
    pass

def OnDeInit():
    """Called when script stops."""
    pass

def OnMidiMsg(msg):
    """Called for incoming MIDI messages."""
    pass

def OnControlChange(msg):
    """Called for CC messages."""
    pass

def OnNoteOn(msg):
    """Called for note-on messages."""
    pass

def OnRefresh(flags):
    """Called when FL Studio state changes."""
    pass
```

### 2. Piano Roll Scripting

**Purpose:** Manipulate notes and markers in the piano roll editor.
**Runs:** Once when user invokes through Scripts menu.
**Available modules:** `flpianoroll`, `enveditor`

```python
import flpianoroll
score = flpianoroll.score
for note in score.notes:
    note.velocity = 0.8  # Set all velocities to 80%
```

### 3. Edison Audio Scripting

**Purpose:** Edit and process audio samples in Edison.
**Runs:** Once within Edison's context.
**Available modules:** `enveditor`

---

## API Module Reference Map

Navigate to the appropriate reference file based on what you need to control.
Read these files ONLY when you need specific API signatures.

### Core Workflow Modules

| Module | Functions | What It Controls | Reference |
|--------|-----------|-----------------|-----------|
| **transport** | 20 | Play, stop, record, position, tempo, looping | [api-transport.md](references/api-transport.md) |
| **mixer** | 69 | Track volume/pan/mute/solo, EQ, routing, effects | [api-mixer.md](references/api-mixer.md) |
| **channels** | 48 | Channel rack, grid bits, step sequencer, notes | [api-channels.md](references/api-channels.md) |

### Arrangement Modules

| Module | Functions | What It Controls | Reference |
|--------|-----------|-----------------|-----------|
| **arrangement** + **patterns** | 9 + 25 | Markers, time, pattern control, groups | [api-arrangement-patterns.md](references/api-arrangement-patterns.md) |
| **playlist** | 41 | Playlist tracks, live mode, performance, blocks | [api-playlist.md](references/api-playlist.md) |

### Device & Communication

| Module | Functions | What It Controls | Reference |
|--------|-----------|-----------------|-----------|
| **device** | 34 | MIDI I/O, sysex, dispatch, hardware refresh | [api-device.md](references/api-device.md) |

### UI & Application Control

| Module | Functions | What It Controls | Reference |
|--------|-----------|-----------------|-----------|
| **ui** + **general** | 71 + 24 | Windows, navigation, undo/redo, version, snap | [api-ui-general.md](references/api-ui-general.md) |

### Plugins

| Module | Functions | What It Controls | Reference |
|--------|-----------|-----------------|-----------|
| **plugins** | 13 | Plugin parameters, presets, names, colors | [api-plugins.md](references/api-plugins.md) |

### Specialized Hardware Display

| Module | Functions | What It Controls | Reference |
|--------|-----------|-----------------|-----------|
| **screen** + **launchMapPages** | 9 + 12 | AKAI Fire screen, launchpad page management | [api-screen-launchmap.md](references/api-screen-launchmap.md) |

### Utilities, Constants & MIDI Reference

| Module | Functions | What It Controls | Reference |
|--------|-----------|-----------------|-----------|
| **utils** + constants | 21 | Color conversion, math, note names, MIDI tables | [api-utils-constants.md](references/api-utils-constants.md) |

### Callbacks & FlMidiMsg

| Module | Functions | What It Controls | Reference |
|--------|-----------|-----------------|-----------|
| **callbacks** | 26 | All callback functions, FlMidiMsg class, event flow | [api-callbacks.md](references/api-callbacks.md) |

---

## Non-MIDI Scripting APIs

### Piano Roll & Edison
Note, Marker, ScriptDialog, score classes for piano roll manipulation plus Edison enveditor utilities.
See [piano-roll-edison.md](references/piano-roll-edison.md)

### FLP File Parsing (PyFLP)
External library for reading/writing .flp project files without FL Studio running. Batch processing, analysis, automated generation.
See [pyflp.md](references/pyflp.md)

---

## Common Patterns

### Minimal MIDI Controller Skeleton

```python
# name=My Controller
# url=https://example.com

import device
import mixer
import transport

def OnInit():
    if device.isAssigned():
        print(f"Connected: {device.getName()}")

def OnDeInit():
    print("Script shut down")

def OnControlChange(msg):
    if msg.data1 == 7:  # Volume CC
        mixer.setTrackVolume(mixer.trackNumber(), msg.data2 / 127.0)
        msg.handled = True

def OnNoteOn(msg):
    track = msg.data1 % 8
    mixer.setActiveTrack(track)
    msg.handled = True

def OnRefresh(flags):
    pass  # Update hardware display here
```

### Key Pattern: Always Check Device Assignment

```python
def OnInit():
    if not device.isAssigned():
        print("No output device linked!")
        return
    # Safe to use device.midiOutMsg() etc.
```

### Key Pattern: Mark Events as Handled

```python
def OnControlChange(msg):
    if msg.data1 == 7:
        mixer.setTrackVolume(0, msg.data2 / 127.0)
        msg.handled = True  # Prevent FL Studio from also processing this
```

### Key Pattern: Send Feedback to Hardware

```python
def OnRefresh(flags):
    if device.isAssigned():
        # Update volume fader LED
        vol = int(mixer.getTrackVolume(0) * 127)
        device.midiOutMsg(0xB0, 0, 7, vol)
```

For complete examples (MIDI learn, scale enforcer, LED feedback, batch quantization, sysex handling, performance monitoring, automation engine, debugging):
See [examples-patterns.md](references/examples-patterns.md)

---

## Best Practices

### Performance
1. Cache module references at top level (import once)
2. Avoid tight loops in MIDI callbacks (keep under 10ms)
3. Batch UI updates; use `device.directFeedback()` for controller echo

### Hardware Integration
1. Always check `device.isAssigned()` before device functions
2. Implement two-way sync for all controls (send feedback on state change)
3. Test on real hardware (virtual ports behave differently)

### Code Organization
1. Separate MIDI mapping from business logic (use a controller class)
2. Keep callbacks responsive; offload complex work
3. Handle edge cases: invalid indices, missing devices, out-of-range values

---

## Troubleshooting

### Script Not Receiving MIDI
1. Check `device.isAssigned()` returns `True`
2. Verify MIDI input port in FL Studio MIDI Settings
3. Ensure callback functions are defined at module level (not nested)
4. Check MIDI message status bytes match expected values

### Piano Roll Script Not Working
1. Verify script is in `Shared\Python\User Scripts` folder
2. Ensure a pattern is open in piano roll before running
3. Access notes via `flpianoroll.score.notes`

### Performance Issues
1. Avoid complex calculations inside `OnIdle()` (called every ~20ms)
2. Don't repeatedly query values that haven't changed
3. Use `device.setHasMeters()` only if peak meters are needed

---

## FAQ

- **Double-click detection:** Use `device.isDoubleClick(index)`
- **Inter-script communication:** Use `device.dispatch(ctrlIndex, message)`
- **LED control:** `device.midiOutMsg(0x90, 0, note, velocity)` for note-on LEDs
- **processMIDICC vs OnControlChange:** Use `On*` callbacks for modern code
- **GUI access:** Limited through `ui` module; full UI automation not available
- **Multiple devices:** Check `device.getName()` to identify, handle per-port

---

## Resources

- **Official FL Studio API:** https://www.image-line.com/fl-studio/modules/python-scripting/
- **PyFLP GitHub:** https://github.com/demberto/PyFLP
- **API Functions:** 427+ across 14 modules | **Last Updated:** 2025

## [Additional Markdown]

### references/api-arrangement-patterns.md

# Arrangement & Patterns Module API Reference

## Table of Contents

- [Arrangement Module (9 functions)](#arrangement-module-9-functions)
  - [addAutoTimeMarker](#addautotimemarker)
  - [currentTime](#currenttime)
  - [currentTimeHint](#currenttimehint)
  - [getMarkerName](#getmarkername)
  - [jumpToMarker](#jumptomarker)
  - [liveSelection](#liveselection)
  - [liveSelectionStart](#liveselectionstart)
  - [selectionEnd](#selectionend)
  - [selectionStart](#selectionstart)
- [Patterns Module (25 functions)](#patterns-module-25-functions)
  - [burnLoop](#burnloop)
  - [clonePattern](#clonepattern)
  - [deselectAll](#deselectall)
  - [ensureValidNoteRecord](#ensurevalidnoterecord)
  - [findFirstNextEmptyPat](#findfirstnextemptypat)
  - [getActivePatternGroup](#getactivepatterngroup)
  - [getBlockSetStatus](#getblocksetstatus)
  - [getChannelLoopStyle](#getchannelloopstyle)
  - [getPatternColor](#getpatterncolor)
  - [getPatternGroupCount](#getpatterngroupcount)
  - [getPatternGroupName](#getpatterngroupname)
  - [getPatternLength](#getpatternlength)
  - [getPatternName](#getpatternname)
  - [getPatternsInGroup](#getpatternsingroup)
  - [isPatternDefault](#ispatterndefault)
  - [isPatternSelected](#ispatternselected)
  - [jumpToPattern](#jumptopattern)
  - [patternCount](#patterncount)
  - [patternMax](#patternmax)
  - [patternNumber](#patternnumber)
  - [selectAll](#selectall)
  - [selectPattern](#selectpattern)
  - [setChannelLoop](#setchannelloop)
  - [setPatternColor](#setpatterncolor)
  - [setPatternName](#setpatternname)

## Arrangement Module (9 functions)

**Total Functions:** 9

### `addAutoTimeMarker`

```python
addAutoTimeMarker(time: int, name: str) -> None
```

*Add an automatic time marker at the given `time`.*

### `currentTime`

```python
currentTime(snap: int) -> int
```

*Returns the current time in the current arrangement, in terms of ticks.*

### `currentTimeHint`

```python
currentTimeHint(mode: int,
    time: int,
    setRecPPB: int = 0,
    isLength: int = 0,) -> str
```

*Returns a hint string for the given time, formatted as: `"Bar:Step:Tick"`.*

### `getMarkerName`

```python
getMarkerName(index: int) -> str
```

*Returns the name of the marker at `index`.*

### `jumpToMarker`

```python
jumpToMarker(delta: int, select: bool) -> None
```

*Jumps to the marker at the given delta index.*

### `liveSelection`

```python
liveSelection(time: int, stop: bool) -> None
```

*Set a live selection point at `time`.*

### `liveSelectionStart`

```python
liveSelectionStart() -> int
```

*Returns the start time of the current live selection.*

### `selectionEnd`

```python
selectionEnd() -> int
```

*Returns the returns the end time of the current selection.*

### `selectionStart`

```python
selectionStart() -> int
```

*Returns the returns the start time of the current selection.*

## Patterns Module (25 functions)

**Total Functions:** 25

### `burnLoop`

```python
burnLoop(index: int, storeUndo: int = 1, updateUi: int = 1) -> None
```

*For a pattern where looping of step sequenced channels is enabled, disable*

### `clonePattern`

```python
clonePattern(index: int | None = None) -> None
```

*Clones the pattern at the given index*

### `deselectAll`

```python
deselectAll() -> None
```

*Deselects all patterns.*

### `ensureValidNoteRecord`

```python
ensureValidNoteRecord(index: int, playNow: int = 0, /) -> int
```

*Ensures valid note on the pattern at `index`.*

### `findFirstNextEmptyPat`

```python
findFirstNextEmptyPat(flags: int, x: int = -1, y: int = -1) -> None
```

*Selects the first or next empty pattern.*

### `getActivePatternGroup`

```python
getActivePatternGroup() -> int
```

*Returns the index of the currently-selected pattern group.*

### `getBlockSetStatus`

```python
getBlockSetStatus(left: int, top: int, right: int, bottom: int) -> int
```

*Returns the status of the live block.*

### `getChannelLoopStyle`

```python
getChannelLoopStyle(pattern: int, channel: int, /) -> int
```

*Return the loop point of the given channel for the pattern at the given*

### `getPatternColor`

```python
getPatternColor(index: int) -> int
```

*Returns the color of the pattern at `index`.*

### `getPatternGroupCount`

```python
getPatternGroupCount() -> int
```

*Returns the number of user-defined pattern groups.*

### `getPatternGroupName`

```python
getPatternGroupName(index: int, /) -> str
```

*Returns the name of the pattern group at index.*

### `getPatternLength`

```python
getPatternLength(index: int) -> int
```

*Returns the length of the pattern at `index` in beats.*

### `getPatternName`

```python
getPatternName(index: int) -> str
```

*Returns the name of the pattern at `index`.*

### `getPatternsInGroup`

```python
getPatternsInGroup(index: int, /) -> tuple[int, ...]
```

*Returns a tuple containing all the patterns in the group at index.*

### `isPatternDefault`

```python
isPatternDefault(index: int) -> bool
```

*Returns whether the pattern at the given index has changed from the default*

### `isPatternSelected`

```python
isPatternSelected(index: int) -> bool
```

*Returns whether the pattern at `index` is selected.*

### `jumpToPattern`

```python
jumpToPattern(index: int) -> None
```

*Scroll the patterns list to the pattern at `index`, then activate it and*

### `patternCount`

```python
patternCount() -> int
```

*Returns the number of patterns in the project which have been modified from*

### `patternMax`

```python
patternMax() -> int
```

*Returns the maximum number of patterns that can be created. In FL Studio*

### `patternNumber`

```python
patternNumber() -> int
```

*Returns the index for the currently active pattern.*

### `selectAll`

```python
selectAll() -> None
```

*Selects all patterns.*

### `selectPattern`

```python
selectPattern(index: int,
    value: int = -1,
    preview: bool = False,) -> None
```

*Selects the pattern at `index`.*

### `setChannelLoop`

```python
setChannelLoop(channel: int, loopPoint: int, /) -> str
```

*Set the loop point of the given channel for the current pattern.*

### `setPatternColor`

```python
setPatternColor(index: int, color: int) -> None
```

*Sets the color of the pattern at `index`.*

### `setPatternName`

```python
setPatternName(index: int, name: str) -> None
```

*Sets the name of pattern at `index`.*

### references/api-callbacks.md

# Callbacks & FlMidiMsg Reference

## Table of Contents

- [Event Processing Flow](#event-processing-flow)
- [FlMidiMsg Class](#flmidimsg-class)
  - [Properties](#properties)
  - [Status Byte Reference](#status-byte-reference)
- [Lifecycle Callbacks](#lifecycle-callbacks)
  - [OnInit](#oninit)
  - [OnDeInit](#ondeinit)
  - [OnFirstConnect](#onfirstconnect)
- [MIDI Input Callbacks](#midi-input-callbacks)
  - [OnMidiIn](#onmidiin)
  - [OnMidiMsg](#onmidimsg)
  - [OnSysEx](#onsysex)
  - [OnMidiOutMsg](#onmidioutmsg)
- [Note Callbacks](#note-callbacks)
  - [OnNoteOn](#onnoteon)
  - [OnNoteOff](#onnoteoff)
- [Control Callbacks](#control-callbacks)
  - [OnControlChange](#oncontrolchange)
  - [OnProgramChange](#onprogramchange)
  - [OnChannelPressure](#onchannelpressure)
  - [OnKeyPressure](#onkeypressure)
  - [OnPitchBend](#onpitchbend)
- [State Change Callbacks](#state-change-callbacks)
  - [OnRefresh](#onrefresh)
  - [OnDoFullRefresh](#ondofullrefresh)
  - [OnIdle](#onidle)
  - [OnDirtyChannel](#ondirtychannel)
  - [OnDirtyMixerTrack](#ondirtymixertrack)
  - [OnProjectLoad](#onprojectload)
  - [OnDisplayZone](#ondisplayzone)
  - [OnUpdateBeatIndicator](#onupdatebeatindicator)
  - [OnUpdateLiveMode](#onupdatelivemode)
  - [OnUpdateMeters](#onupdatemeters)
  - [OnSendTempMsg](#onsendtempmsg)
  - [OnWaitingForInput](#onwaitingforinput)
- [API Version History](#api-version-history)

---

## Event Processing Flow

When a MIDI message arrives, FL Studio dispatches it through callbacks in the following order. If a callback sets `msg.handled = True`, processing stops and later callbacks are not called.

```
OnMidiIn -> OnMidiMsg -> OnNoteOn | OnNoteOff | OnControlChange | OnPitchBend | OnProgramChange | OnChannelPressure | OnKeyPressure | OnSysEx
```

For simple scripts, the specialized callbacks (`OnNoteOn`, `OnControlChange`, etc.) can be used as an alternative to writing more complex event handling code inside `OnMidiMsg`. If an event is not handled by an earlier callback, it is passed to later callbacks.

---

## FlMidiMsg Class

All MIDI callbacks receive an `FlMidiMsg` object. Set `msg.handled = True` to prevent further processing.

### Properties

```python
class FlMidiMsg:
    status: int          # MIDI status byte (0x80-0xFF)
    data1: int           # First data byte
    data2: int           # Second data byte
    port: int            # MIDI port number
    handled: bool        # Set to True to prevent further processing
    timestamp: int       # Event timestamp

    # Convenience properties:
    note: int            # Decoded note number (for note messages)
    velocity: int        # Decoded velocity (for note messages)
    controllerNumber: int # CC number (for CC messages)
    value: int           # CC value (for CC messages)
```

### Status Byte Reference

```python
NOTEOFF = 0x80-0x8F          # Note off
NOTEON = 0x90-0x9F           # Note on
POLYAFTERTOUCH = 0xA0-0xAF   # Polyphonic key pressure
CONTROLCHANGE = 0xB0-0xBF    # CC
PROGRAMCHANGE = 0xC0-0xCF    # Program change
CHANNELAFTERTOUCH = 0xD0-0xDF # Channel pressure
PITCHBEND = 0xE0-0xEF        # Pitch bend
SYSTEMMESSAGE = 0xF0-0xFF    # System messages
```

---

## Lifecycle Callbacks

### `OnInit`

```python
OnInit() -> None
```

*Called when FL Studio initializes the script.*

### `OnDeInit`

```python
OnDeInit() -> None
```

*Called before FL Studio de-initializes the script.*

### `OnFirstConnect`

```python
OnFirstConnect() -> None
```

*Called when the device is connected for the first time ever.*

---

## MIDI Input Callbacks

### `OnMidiIn`

```python
OnMidiIn(msg: FlMidiMsg) -> None
```

*Called when any MIDI message is received.*

### `OnMidiMsg`

```python
OnMidiMsg(msg: FlMidiMsg) -> None
```

*Called after OnMidiIn if the event was not handled.*

### `OnSysEx`

```python
OnSysEx(msg: FlMidiMsg) -> None
```

*Called after OnMidiMsg for system-exclusive MIDI messages.*

### `OnMidiOutMsg`

```python
OnMidiOutMsg(msg: FlMidiMsg) -> None
```

*Called when MIDI messages are sent from the host.*

---

## Note Callbacks

### `OnNoteOn`

```python
OnNoteOn(msg: FlMidiMsg) -> None
```

*Called after OnMidiMsg for note-on MIDI events.*

### `OnNoteOff`

```python
OnNoteOff(msg: FlMidiMsg) -> None
```

*Called after OnMidiMsg for note-off MIDI events.*

---

## Control Callbacks

### `OnControlChange`

```python
OnControlChange(msg: FlMidiMsg) -> None
```

*Called after OnMidiMsg for control change (CC) events.*

### `OnProgramChange`

```python
OnProgramChange(msg: FlMidiMsg) -> None
```

*Called after OnMidiMsg for program change MIDI events.*

### `OnChannelPressure`

```python
OnChannelPressure(msg: FlMidiMsg) -> None
```

*Called after OnMidiMsg for channel pressure events.*

### `OnKeyPressure`

```python
OnKeyPressure(msg: FlMidiMsg) -> None
```

*Called after OnMidiMsg for key pressure (note aftertouch) events.*

### `OnPitchBend`

```python
OnPitchBend(msg: FlMidiMsg) -> None
```

*Called after OnMidiMsg for pitch bend MIDI events.*

---

## State Change Callbacks

### `OnRefresh`

```python
OnRefresh(flags: int) -> None
```

*Called when certain events occur within FL Studio. Scripts should use the flags parameter to determine what changed.*

### `OnDoFullRefresh`

```python
OnDoFullRefresh() -> None
```

*Similar to OnRefresh, but everything should be refreshed.*

### `OnIdle`

```python
OnIdle() -> None
```

*Called frequently (roughly once every 20ms). Scripts can use this callback for periodic tasks.*

### `OnDirtyChannel`

```python
OnDirtyChannel(index: int) -> None
```

*Called when a channel on the channel rack has changed status.*

### `OnDirtyMixerTrack`

```python
OnDirtyMixerTrack(index: int) -> None
```

*Called when a mixer track has changed status.*

### `OnProjectLoad`

```python
OnProjectLoad(status: Literal[0, 100, 101]) -> None
```

*Called when a project is loaded.*

### `OnDisplayZone`

```python
OnDisplayZone() -> None
```

*Called when the playlist zone has changed.*

### `OnUpdateBeatIndicator`

```python
OnUpdateBeatIndicator(value: Literal[0, 1, 2]) -> None
```

*Called when the beat indicator should be updated.*

### `OnUpdateLiveMode`

```python
OnUpdateLiveMode(lastTrack: int) -> None
```

*Called when something about performance mode has changed.*

### `OnUpdateMeters`

```python
OnUpdateMeters() -> None
```

*Called when peak meters need to be updated.*

### `OnSendTempMsg`

```python
OnSendTempMsg(message: str, duration: int) -> None
```

*Called when a hint message should be displayed on the controller.*

### `OnWaitingForInput`

```python
OnWaitingForInput() -> None
```

*Called when FL Studio is in [waiting mode](https://www.image-line.com/support/flstudio_online_manual/html/toolbar_panels.htm#panel_shortcuticons_wait).*

---

## API Version History

The FL Studio Python API has evolved significantly:

- **v1** - Initial release with basic transport/mixer control
- **v18** - Added setMasterSync/getMasterSync
- **v19** - Enhanced device synchronization
- **v20** - Expanded UI module capabilities
- **v25** - Added getDeviceID for sysex handling
- **v32** - Slot color manipulation

Check your API version with:
```python
import general
print(f"API v{general.getVersion()}")
```

### references/api-channels.md

# Channels Module API Reference

## Table of Contents

**Total Functions:** 48

### Channel Query & Counting
- [`channelCount`](#channelcount) - Returns the number of channels on the channel rack
- [`channelNumber`](#channelnumber) - Returns the global index of the first selected channel
- [`getChannelIndex`](#getchannelindex) - Returns the global index of a channel given the group index
- [`getChannelType`](#getchanneltype) - Returns the type of instrument loaded into the channel rack
- [`getRecEventId`](#getreceventid) - Return the starting point of REC event IDs for the channel

### Channel Selection
- [`deselectAll`](#deselectall) - Deselects all channels in the current channel group
- [`isChannelSelected`](#ischannelselected) - Returns whether the channel at index is selected
- [`selectAll`](#selectall) - Selects all channels in the current channel group
- [`selectChannel`](#selectchannel) - Select the channel at index (respecting groups)
- [`selectOneChannel`](#selectonechannel) - Exclusively select the channel at index
- [`selectedChannel`](#selectedchannel) - Returns the index of the first selected channel
- [`isHighLighted`](#ishighlighted) - Returns True when a red highlight rectangle is displayed

### Channel Properties (Get)
- [`getChannelColor`](#getchannelcolor) - Returns the color of the channel
- [`getChannelMidiInPort`](#getchannelmidiinport) - Returns the MIDI-in port associated with the channel
- [`getChannelName`](#getchannelname) - Returns the name of the channel
- [`getChannelPan`](#getchannelpan) - Returns the normalized pan of the channel
- [`getChannelPitch`](#getchannelpitch) - Returns the current pitch bend (or range) of the channel
- [`getChannelVolume`](#getchannelvolume) - Returns the normalized volume of the channel
- [`getActivityLevel`](#getactivitylevel) - Return the note activity level for channel

### Channel Properties (Set)
- [`setChannelColor`](#setchannelcolor) - Sets the color of the channel
- [`setChannelName`](#setchannelname) - Sets the name of the channel
- [`setChannelPan`](#setchannelpan) - Sets the normalized pan of the channel
- [`setChannelPitch`](#setchannelpitch) - Sets the pitch of the channel
- [`setChannelVolume`](#setchannelvolume) - Sets the normalized volume of the channel

### Channel State
- [`isChannelMuted`](#ischannelmuted) - Returns whether channel is muted
- [`isChannelSolo`](#ischannelsolo) - Returns whether channel is solo
- [`muteChannel`](#mutechannel) - Toggles the mute state of the channel
- [`soloChannel`](#solochannel) - Toggles the solo state of the channel

### Grid Bit / Step Sequencer
- [`getGridBit`](#getgridbit) - Returns whether the grid bit on channel is set
- [`getGridBitWithLoop`](#getgridbitwithloop) - Get value of grid bit accounting for loop
- [`isGridBitAssigned`](#isgridbitassigned) - Returns True when the grid bit is assigned
- [`setGridBit`](#setgridbit) - Sets the value of the grid bit on channel
- [`getCurrentStepParam`](#getcurrentstepparam) - Get current step parameter for channel
- [`getStepParam`](#getstepparam) - Get the values of properties associated with a step
- [`setStepParameterByIndex`](#setstepparameterbyindex) - Set the value of a step parameter
- [`quickQuantize`](#quickquantize) - Perform a quick quantize operation on the channel

### Mixer Routing
- [`getTargetFxTrack`](#gettargetfxtrack) - Returns the mixer track that the channel is linked to
- [`setTargetFxTrack`](#settargetfxtrack) - Sets the mixer track that the channel is linked to

### MIDI & Events
- [`midiNoteOn`](#midinoteon) - Set a MIDI Note for the channel
- [`incEventValue`](#inceventvalue) - Get event value increased by step
- [`processRECEvent`](#processrecevent) - Processes a recording event

### Editor & UI
- [`closeGraphEditor`](#closegrapheditor) - Close the graph editor
- [`focusEditor`](#focuseditor) - Focus the plugin window for the channel
- [`isGraphEditorVisible`](#isgrapheditorvisible) - Returns whether the graph editor is currently visible
- [`showCSForm`](#showcsform) - Show the channel settings window
- [`showEditor`](#showeditor) - Toggle whether the plugin window is shown
- [`showGraphEditor`](#showgrapheditor) - Show the graph editor for a step parameter
- [`updateGraphEditor`](#updategrapheditor) - Update the graph editor

---

## CHANNELS Module

**Total Functions:** 48

### `channelCount`

```python
channelCount(globalCount: bool = False) -> int
```

*Returns the number of channels on the channel rack. Respect for groups is*

### `channelNumber`

```python
channelNumber(canBeNone: bool = False, offset: int = 0) -> int
```

*Returns the global index of the first selected channel, otherwise the nth*

### `closeGraphEditor`

```python
closeGraphEditor(index: int, /) -> None
```

*???*

### `deselectAll`

```python
deselectAll() -> None
```

*Deselects all channels in the current channel group.*

### `getGridBit`

```python
def getGridBit(
    index: int,
    position: int,
    useGlobalIndex: bool = False,
) -> bool
```

*Returns whether the grid bit on channel at `index` in `position` is set.*

### `focusEditor`

```python
focusEditor(index: int, useGlobalIndex: bool = False) -> None
```

*Focus the plugin window for the channel at `index`.*

### `getActivityLevel`

```python
getActivityLevel(index: int, useGlobalIndex: bool = False) -> float
```

*Return the note activity level for channel at `index`. Activity level*

### `getChannelColor`

```python
getChannelColor(index: int, useGlobalIndex: bool = False) -> int
```

*Returns the color of the channel at `index`.*

### `getChannelIndex`

```python
getChannelIndex(index: int) -> int
```

*Returns the global index of a channel given the group `index`.*

### `getChannelMidiInPort`

```python
getChannelMidiInPort(index: int, useGlobalIndex: bool = False) -> int
```

*Returns the MIDI-in port associated with the channel at `index`.*

### `getChannelName`

```python
getChannelName(index: int, useGlobalIndex: bool = False) -> str
```

*Returns the name of the channel at `index`.*

### `getChannelPan`

```python
getChannelPan(index: int, useGlobalIndex: bool = False) -> float
```

*Returns the normalized pan of the channel at `index`, where `-1.0` is 100%*

### `getChannelPitch`

```python
getChannelPitch(index: int,
    mode: Literal[1, 2],
    useGlobalIndex: bool = False,
) -> int:
    ...


@overload
def getChannelPitch(
    index: int,
    mode: Literal[0] = 0,
    useGlobalIndex: bool = False,
) -> float:
    ...


def getChannelPitch(
    index: int,
    mode: int = 0,
    useGlobalIndex: bool = False,) -> 'float | int'
```

*Returns the current pitch bend (or range) of the channel at `index`. The*

### `getChannelType`

```python
getChannelType(index: int, useGlobalIndex: bool = False) -> int
```

*Returns the type of instrument loaded into the channel rack at `index`.*

### `getChannelVolume`

```python
getChannelVolume(index: int,
    mode: bool = False,
    useGlobalIndex: bool = False,) -> float
```

*Returns the normalized volume of the channel at `index`, where `0.0` is the*

### `getCurrentStepParam`

```python
getCurrentStepParam(index: int,
    step: int,
    param: int,
    useGlobalIndex: bool = False,) -> int
```

*Get current step parameter for channel at `index` and for step at `step`.*

### `getGridBitWithLoop`

```python
getGridBitWithLoop(index: int,
    position: int,
    useGlobalIndex: bool = False,) -> bool
```

*Get value of grid bit on channel `index` in `position` accounting for*

### `getRecEventId`

```python
getRecEventId(index: int, useGlobalIndex: bool = False) -> int
```

*Return the starting point of REC event IDs for the channel at `index`.*

### `getStepParam`

```python
getStepParam(step: int,
    param: int,
    index: int,
    startPos: int,
    padsStride: int = 16,
    useGlobalIndex: bool = False,) -> int
```

*Get the values of properties associated with a step in the step sequencer.*

### `getTargetFxTrack`

```python
getTargetFxTrack(index: int, useGlobalIndex: bool = False) -> int
```

*Returns the mixer track that the channel at `index` is linked to.*

### `incEventValue`

```python
incEventValue(eventId: int, step: int, res: float = 1 / 24) -> int
```

*Get event value increased by step.*

### `isChannelMuted`

```python
isChannelMuted(index: int, useGlobalIndex: bool = False) -> bool
```

*Returns whether channel is muted (`True`) or not (`False`).*

### `isChannelSelected`

```python
isChannelSelected(index: int, useGlobalIndex: bool = False) -> bool
```

*Returns whether the channel at `index` is selected.*

### `isChannelSolo`

```python
isChannelSolo(index: int, useGlobalIndex: bool = False) -> bool
```

*Returns whether channel is solo (`True`) or not (`False`).*

### `isGraphEditorVisible`

```python
isGraphEditorVisible() -> bool
```

*Returns whether the graph editor is currently visible.*

### `isGridBitAssigned`

```python
isGridBitAssigned(index: int, useGlobalIndex: bool = False) -> bool
```

*Returns `True` when the grid bit at `index` is assigned.*

### `isHighLighted`

```python
isHighLighted() -> bool
```

*Returns `True` when a red highlight rectangle is displayed on the channel*

### `midiNoteOn`

```python
midiNoteOn(indexGlobal: int,
    note: int,
    velocity: int,
    channel: int = -1,) -> None
```

*Set a MIDI Note for the channel at `indexGlobal` (not respecting groups).*

### `muteChannel`

```python
muteChannel(index: int,
    value: int = -1,
    useGlobalIndex: bool = False,) -> None
```

*Toggles the mute state of the channel at `index`.*

### `processRECEvent`

```python
processRECEvent(eventId: int, value: int, flags: int, /) -> int
```

*Processes a recording event.*

### `quickQuantize`

```python
quickQuantize(index: int,
    startOnly: int = 1,
    useGlobalIndex: bool = False,) -> None
```

*Perform a quick quantize operation on the channel at index*

### `selectAll`

```python
selectAll() -> None
```

*Selects all channels in the current channel group.*

### `selectChannel`

```python
selectChannel(index: int,
    value: int = -1,
    useGlobalIndex: bool = False,) -> None
```

*Select the channel at `index` (respecting groups).*

### `selectOneChannel`

```python
selectOneChannel(index: int, useGlobalIndex: bool = False) -> None
```

*Exclusively select the channel at `index` (deselecting any other selected*

### `selectedChannel`

```python
selectedChannel(canBeNone: bool = False,
    offset: int = 0,
    indexGlobal: bool = False,) -> int
```

*Returns the index of the first selected channel, otherwise the nth selected*

### `setChannelColor`

```python
setChannelColor(index: int,
    color: int,
    useGlobalIndex: bool = False,) -> None
```

*Sets the color of the channel at `index`.*

### `setChannelName`

```python
setChannelName(index: int,
    name: str,
    useGlobalIndex: bool = False,) -> None
```

*Sets the name of the channel at `index`.*

### `setChannelPan`

```python
setChannelPan(index: int,
    pan: float,
    pickupMode: int = midi.PIM_None,
    useGlobalIndex: bool = False,) -> None
```

*Sets the normalized pan of the channel at `index`, where `-1.0` is 100%*

### `setChannelPitch`

```python
setChannelPitch(index: int,
    value: float,
    mode: int = 0,
    pickupMode: int = midi.PIM_None,
    useGlobalIndex: bool = False,) -> None
```

*Sets the pitch of the channel at `index` to value. The `mode` parameter is*

### `setChannelVolume`

```python
setChannelVolume(index: int,
    volume: float,
    pickupMode: int = midi.PIM_None,
    useGlobalIndex: bool = False,) -> None
```

*Sets the normalized volume of the channel at `index`, where `0.0` is the*

### `setGridBit`

```python
setGridBit(index: int,
    position: int,
    value: bool,
    useGlobalIndex: bool = False,) -> None
```

*Sets the value of the grid bit on channel at `index` in `position`.*

### `setStepParameterByIndex`

```python
setStepParameterByIndex(index: int,
    patNum: int,
    step: int,
    param: int,
    value: int,
    useGlobalIndex: bool = False,) -> None
```

*Set the value of a step parameter at the given location.*

### `setTargetFxTrack`

```python
setTargetFxTrack(channelIndex: int,
    mixerIndex: int,
    useGlobalIndex: bool = False,) -> None
```

*Sets the mixer track that the channel at `index` is linked to.*

### `showCSForm`

```python
showCSForm(index: int,
    state: int = 1,
    useGlobalIndex: bool = False,) -> None
```

*Show the channel settings window (or plugin window for plugins) for channel*

### `showEditor`

```python
showEditor(index: int,
    value: int = -1,
    useGlobalIndex: bool = False,) -> None
```

*Toggle whether the plugin window for the channel at `index` is shown. The*

### `showGraphEditor`

```python
showGraphEditor(temporary: bool,
    param: int,
    step: int,
    index: int,
    useGlobalIndex: bool = True,) -> None
```

*Show the graph editor for a step parameter on the channel at `index`.*

### `soloChannel`

```python
soloChannel(index: int, useGlobalIndex: bool = False) -> None
```

*Toggles the solo state of the channel at `index`.*

### `updateGraphEditor`

```python
updateGraphEditor() -> None
```

*???*

### references/api-device.md

# Device Module API Reference

**Total Functions:** 34

## Table of Contents

### Device Info
- [getName](#getname)
- [getDeviceID](#getdeviceid)
- [getPortNumber](#getportnumber)
- [isAssigned](#isassigned)
- [isMidiOutAssigned](#ismidioutassigned)

### MIDI Output
- [midiOutMsg](#midioutmsg)
- [midiOutNewMsg](#midioutnewmsg)
- [midiOutSysex](#midioutsysex)
- [directFeedback](#directfeedback)

### Sysex/Text
- [sendMsgGeneric](#sendmsggeneric)

### Dispatch
- [dispatch](#dispatch)
- [dispatchReceiverCount](#dispatchreceivercount)
- [dispatchGetReceiverPortNumber](#dispatchgetreceiverportnumber)

### Event Linking
- [findEventID](#findeventid)
- [getLinkedValue](#getlinkedvalue)
- [getLinkedInfo](#getlinkedinfo)
- [getLinkedParamName](#getlinkedparamname)
- [getLinkedValueString](#getlinkedvaluestring)
- [getLinkedChannel](#getlinkedchannel)
- [linkToLastTweaked](#linktolasttweaked)

### Refresh
- [fullRefresh](#fullrefresh)
- [createRefreshThread](#createrefreshthread)
- [destroyRefreshThread](#destroyrefreshthread)
- [hardwareRefreshMixerTrack](#hardwarerefreshmixertrack)

### Utilities
- [isDoubleClick](#isdoubleclick)
- [repeatMidiEvent](#repeatmidievent)
- [stopRepeatMidiEvent](#stoprepeatevent)
- [getIdleElapsed](#getidleelapsed)

### Track
- [baseTrackSelect](#basetrackselect)
- [setHasMeters](#sethasmeters)

### Sync
- [getMasterSync](#getmastersync)
- [setMasterSync](#setmastersync)

### MIDI Processing
- [processMIDICC](#processmidicc)
- [forwardMIDICC](#forwardmidicc)

---

## Device Info

### `getName`

```python
getName() -> str
```

*Returns the name of the device.*

### `getDeviceID`

```python
getDeviceID() -> bytes
```

*Returns the unique device identifier of the connected device, as determined*

### `getPortNumber`

```python
getPortNumber() -> int
```

*Returns the port number for the input device that the script is attached*

### `isAssigned`

```python
isAssigned() -> bool
```

*Returns `True` if an output interface is linked to the script, meaning that*

### `isMidiOutAssigned`

```python
isMidiOutAssigned() -> bool
```

*???*

---

## MIDI Output

### `midiOutMsg`

```python
midiOutMsg(message: int) -> None:
    ...


@overload
def midiOutMsg(message: int, channel: int, data1: int, data2: int) -> None:
    ...


def midiOutMsg(
    message: int,
    channel: int = -1,
    data1: int = -1,
    data2: int = -1,) -> None
```

*Sends a MIDI message to the linked output device.*

### `midiOutNewMsg`

```python
midiOutNewMsg(slotIndex: int, message: int) -> None
```

*Sends a MIDI message to the linked output device, but only if the*

### `midiOutSysex`

```python
midiOutSysex(message: bytes) -> None
```

*Send a sysex message to the (linked) output device.*

### `directFeedback`

```python
directFeedback(eventData: FlMidiMsg, /) -> None
```

*Send a received message to the linked output device.*

---

## Sysex/Text

### `sendMsgGeneric`

```python
sendMsgGeneric(id: int,
    message: str,
    lastMsg: str,
    offset: int = 0,
    /,) -> str
```

*Send a text string as a sysex message to the linked output device.*

---

## Dispatch

### `dispatch`

```python
dispatch(ctrlIndex: int,
    message: Literal[0xF0],
    sysex: bytes,
) -> None:
    ...


@overload
def dispatch(
    ctrlIndex: int,
    message: int,
) -> None:
    ...


def dispatch(
    ctrlIndex: int,
    message: int,
    sysex: bytes | None = None,) -> None
```

*Dispatch a MIDI message (either via a standard MIDI Message or through a*

### `dispatchReceiverCount`

```python
dispatchReceiverCount() -> int
```

*Returns the number of device scripts that this script can dispatch to.*

### `dispatchGetReceiverPortNumber`

```python
dispatchGetReceiverPortNumber(ctrlIndex: int) -> int
```

*Returns the port of the receiver device specified by `ctrlIndex`.*

---

## Event Linking

### `findEventID`

```python
findEventID(controlId: int, flags: int = 0) -> int
```

*Given a hardware control ID, returns the eventId of the software control*

### `getLinkedValue`

```python
getLinkedValue(eventID: int) -> float
```

*Returns value of the software control associated with `eventID` between*

### `getLinkedInfo`

```python
getLinkedInfo(eventID: int) -> int
```

*Returns information about a linked control via `eventID`.*

### `getLinkedParamName`

```python
getLinkedParamName(eventID: int) -> str
```

*Returns the parameter name of the REC event at `eventID`.*

### `getLinkedValueString`

```python
getLinkedValueString(eventID: int) -> str
```

*Returns text value of the REC event at `eventID`.*

### `getLinkedChannel`

```python
getLinkedChannel(eventId: int) -> int
```

*Returns the MIDI channel associated with a linked control.*

### `linkToLastTweaked`

```python
linkToLastTweaked(controlIndex: int,
    channel: int,
    global_link: bool = False,
    eventId: int = midi.REC_None,) -> int
```

*Links the control with the given index to the last tweaked parameter.*

---

## Refresh

### `fullRefresh`

```python
fullRefresh() -> None
```

*Trigger a previously started threaded refresh. If there is none, the*

### `createRefreshThread`

```python
createRefreshThread() -> None
```

*Start a threaded refresh of the entire MIDI device.*

### `destroyRefreshThread`

```python
destroyRefreshThread() -> None
```

*Stop a previously started threaded refresh.*

### `hardwareRefreshMixerTrack`

```python
hardwareRefreshMixerTrack(index: int) -> None
```

*Hardware refresh mixer track at `index`.*

---

## Utilities

### `isDoubleClick`

```python
isDoubleClick(index: int) -> bool
```

*Returns whether the function was called with the same index shortly*

### `repeatMidiEvent`

```python
repeatMidiEvent(eventData: FlMidiMsg,
    delay: int = 300,
    rate: int = 300,) -> None
```

*Start repeatedly sending out the message in `eventData` every `rate` ms*

### `stopRepeatMidiEvent`

```python
stopRepeatMidiEvent() -> None
```

*Stop sending a currently repeating MIDI event.*

### `getIdleElapsed`

```python
getIdleElapsed() -> float
```

*???*

---

## Track

### `baseTrackSelect`

```python
baseTrackSelect(index: int, step: int) -> None
```

*Base track selection (for control surfaces). Set `step` to `MaxInt` to*

### `setHasMeters`

```python
setHasMeters() -> None
```

*Registers the controller as having peak meters, meaning that the*

---

## Sync

### `getMasterSync`

```python
getMasterSync() -> bool
```

*Returns the value of the "send master sync" option in FL Studio's MIDI*

### `setMasterSync`

```python
setMasterSync(value: bool) -> None
```

*Control the value of the "send master sync" option in FL Studio's MIDI*

---

## MIDI Processing

### `processMIDICC`

```python
processMIDICC(eventData: FlMidiMsg) -> None
```

*Let FL Studio process a MIDI CC message.*

### `forwardMIDICC`

```python
forwardMIDICC(message: int, mode: int = 1) -> None
```

*Forwards a MIDI CC message to the currently focused plugin.*

### references/api-mixer.md

# Mixer Module API Reference

## Table of Contents

**Total Functions:** 69

### Track Management
- [afterRoutingChanged](#afterroutingchanged)
- [trackCount](#trackcount)
- [trackNumber](#tracknumber)

### Volume/Pan/Stereo
- [getTrackVolume](#gettrackvolume)
- [setTrackVolume](#settrackvolume)
- [getTrackPan](#gettrackpan)
- [setTrackPan](#settrackpan)
- [getTrackStereoSep](#gettrackstereosep)
- [setTrackStereoSep](#settrackstereosep)

### Mute/Solo/Arm
- [muteTrack](#mutetrack)
- [soloTrack](#solotrack)
- [armTrack](#armtrack)
- [enableTrack](#enabletrack)
- [isTrackMuted](#istrackmuted)
- [isTrackSolo](#istracksolo)
- [isTrackArmed](#istrackarmed)
- [isTrackEnabled](#istrackenabled)
- [isTrackMuteLock](#isTrackmutelock)

### EQ
- [getEqBandCount](#geteqbandcount)
- [getEqBandwidth](#geteqbandwidth)
- [getEqFrequency](#geteqfrequency)
- [getEqGain](#geteqgain)
- [setEqBandwidth](#seteqbandwidth)
- [setEqFrequency](#seteqfrequency)
- [setEqGain](#seteqgain)

### Routing
- [getRouteSendActive](#getroutesendactive)
- [getRouteToLevel](#getroutetolevel)
- [setRouteTo](#setrouteto)
- [setRouteToLevel](#setroutetolevel)
- [linkChannelToTrack](#linkchanneltotrack)
- [linkTrackToChannel](#linktracktochannel)

### Effects/Plugins
- [enableTrackSlots](#enabletrackslots)
- [isTrackSlotsEnabled](#istrackslotsenabled)
- [focusEditor](#focuseditor)
- [getTrackPluginId](#gettrackpluginid)
- [isTrackPluginValid](#istrackpluginvalid)
- [isTrackAutomationEnabled](#istrackautomationenabled)
- [getActiveEffectIndex](#getactiveeffectindex)

### Selection
- [selectAll](#selectall)
- [deselectAll](#deselectall)
- [selectTrack](#selecttrack)
- [setActiveTrack](#setactivetrack)
- [isTrackSelected](#istrackselected)
- [setTrackNumber](#settracknumber)

### Track Properties
- [getTrackName](#gettrackname)
- [setTrackName](#settrackname)
- [getTrackColor](#gettrackcolor)
- [setTrackColor](#settrackcolor)
- [getTrackDockSide](#gettrackdockside)
- [getTrackInfo](#gettrackinfo)
- [isTrackRevPolarity](#istrackrevpolarity)
- [revTrackPolarity](#revtrackpolarity)
- [isTrackSwapChannels](#istrackswapchannels)
- [swapTrackChannels](#swaptrackchannels)
- [getSlotColor](#getslotcolor)
- [setSlotColor](#setslotcolor)

### Peaks/Meters
- [getTrackPeaks](#gettrackpeaks)
- [getLastPeakVol](#getlastpeakvol)
- [getRecPPS](#getrecpps)
- [getSongStepPos](#getsongsteppos)
- [getSongTickPos](#getsongtickpos)

### Recording
- [getTrackRecordingFileName](#gettrackrecordingfilename)

### Events
- [automateEvent](#automateevent)
- [getEventValue](#geteventvalue)
- [getEventIDName](#geteventidname)
- [getEventIDValueString](#geteventidvaluestring)
- [getAutoSmoothEventValue](#getautosmootheventvalue)
- [remoteFindEventValue](#remotefindeventvalue)

### Tempo
- [getCurrentTempo](#getcurrenttempo)

---

## MIXER Module

### `afterRoutingChanged`

```python
afterRoutingChanged() -> None
```

*Notify FL Studio that channel routings have changed.*

### `armTrack`

```python
armTrack(index: int) -> None
```

*Toggles whether the track at index is armed for recording.*

### `automateEvent`

```python
automateEvent(index: int,
    value: int,
    flags: int,
    speed: int = 0,
    isIncrement: int = 0,
    res: float = midi.EKRes,) -> int
```

*Automate event.*

### `deselectAll`

```python
deselectAll() -> None
```

*Deselects all tracks.*

### `enableTrack`

```python
enableTrack(index: int) -> None
```

*Toggles whether the track at `index` is enabled.*

### `enableTrackSlots`

```python
enableTrackSlots(index: int, value: bool = False) -> None
```

*Toggle whether all effects are enabled on a track.*

### `focusEditor`

```python
focusEditor(index: int, plugIndex: int) -> None
```

*Focus the editor the effect plugin at the given location.*

### `getActiveEffectIndex`

```python
getActiveEffectIndex() -> tuple[int, int] | None
```

*Returns the index of the active effects plugin, or None if there isn't one.*

### `getAutoSmoothEventValue`

```python
getAutoSmoothEventValue(index: int, locked: int = 1) -> int
```

*Returns auto smooth event value.*

### `getCurrentTempo`

```python
getCurrentTempo(asInt: Literal[True]) -> int:
    ...


@overload
def getCurrentTempo(asInt: Literal[False] = False) -> float:
    ...


def getCurrentTempo(asInt: bool = False) -> 'int | float'
```

*Returns the current tempo of the song.*

### `getEqBandCount`

```python
getEqBandCount() -> int
```

*Returns the number of bands in the built-in EQ.*

### `getEqBandwidth`

```python
getEqBandwidth(index: int, band: int) -> float
```

*Returns the bandwidth of the given band on the given track for the built-in*

### `getEqFrequency`

```python
getEqFrequency(index: int, band: int, mode: int = 0) -> float
```

*Returns the frequency of the given band on the given track for the built-in*

### `getEqGain`

```python
getEqGain(index: int, band: int, mode: int = 0) -> float
```

*Returns the gain of the given band on the given track for the built-in EQ.*

### `getEventIDName`

```python
getEventIDName(index: int, shortname: int = 0) -> str
```

*Returns event name for event at `index`.*

### `getEventIDValueString`

```python
getEventIDValueString(index: int, value: int) -> str
```

*Returns event value as a string.*

### `getEventValue`

```python
getEventValue(index: int,
    value: int = midi.MaxInt,
    smoothTarget: int = 1,) -> int
```

*Returns event value from MIDI.*

### `getLastPeakVol`

```python
getLastPeakVol(section: int) -> float
```

*Returns last peak volume.*

### `getRecPPS`

```python
getRecPPS() -> int
```

*Returns the recording PPS.*

### `getRouteSendActive`

```python
getRouteSendActive(index: int, destIndex: int) -> bool
```

*Return whether the track at `index` is routed to the track at `destIndex`*

### `getRouteToLevel`

```python
getRouteToLevel(index: int, destIndex: int) -> float
```

*Get the send level for the route between `index` and `destIndex`.*

### `getSlotColor`

```python
getSlotColor(index: int, slot: int) -> int
```

*Returns the color of a mixer track FX slot.*

### `getSongStepPos`

```python
getSongStepPos() -> int
```

*Returns the current position in the song, measured in steps.*

### `getSongTickPos`

```python
getSongTickPos(mode: Literal[0] = 0) -> int:
    ...


@overload
def getSongTickPos(mode: Literal[1, 2]) -> float:
    ...


def getSongTickPos(mode: int = midi.ST_Int) -> 'int | float'
```

*Returns the current position in the song, measured in ticks.*

### `getTrackColor`

```python
getTrackColor(index: int) -> int
```

*Returns the color of the track at `index`.*

### `getTrackDockSide`

```python
getTrackDockSide(index: int) -> int
```

*Returns the dock side of the mixer for track at `index`.*

### `getTrackInfo`

```python
getTrackInfo(mode: int) -> int
```

*Returns the index of a special mixer track depending on `mode`.*

### `getTrackName`

```python
getTrackName(index: int) -> str
```

*Returns the name of the track at `index`.*

### `getTrackPan`

```python
getTrackPan(index: int) -> float
```

*Returns the pan of the track at `index`. Pan lies within the range*

### `getTrackPeaks`

```python
getTrackPeaks(index: int, mode: int) -> float
```

*Returns the current audio peak value for the track at `index`.*

### `getTrackPluginId`

```python
getTrackPluginId(index: int, plugIndex: int) -> int
```

*Returns the plugin ID of the plugin on track `index` in slot `plugIndex`.*

### `getTrackRecordingFileName`

```python
getTrackRecordingFileName(index: int) -> str
```

*Returns the file name for audio being recorded on the track at `index`.*

### `getTrackStereoSep`

```python
getTrackStereoSep(index: int) -> float
```

*Returns the stereo separation of the track at `index`. Stereo separation*

### `getTrackVolume`

```python
getTrackVolume(index: int, mode: int = 0) -> float
```

*Returns the volume of the track at `index`. Volume lies within the range*

### `isTrackArmed`

```python
isTrackArmed(index: int) -> bool
```

*Returns whether the track at `index` is armed for recording.*

### `isTrackAutomationEnabled`

```python
isTrackAutomationEnabled(index: int, plugIndex: int) -> bool
```

*Returns whether the plugin at `plugIndex` on track at `index` has*

### `isTrackEnabled`

```python
isTrackEnabled(index: int) -> bool
```

*Returns whether the track at `index` is enabled*

### `isTrackMuteLock`

```python
isTrackMuteLock(index: int) -> bool
```

*Returns whether the mute state of the track at `index` is locked.*

### `isTrackMuted`

```python
isTrackMuted(index: int) -> bool
```

*Returns whether the track at `index` is muted.*

### `isTrackPluginValid`

```python
isTrackPluginValid(index: int, plugIndex: int) -> bool
```

*Returns whether a plugin on track `index` in slot `plugIndex` is valid*

### `isTrackRevPolarity`

```python
isTrackRevPolarity(index: int) -> bool
```

*Returns whether the polarity is reversed for the track at `index`.*

### `isTrackSelected`

```python
isTrackSelected(index: int) -> bool
```

*Returns whether the track at `index` is selected.*

### `isTrackSlotsEnabled`

```python
isTrackSlotsEnabled(index: int) -> bool
```

*Returns whether effects are enabled for a particular track, using the*

### `isTrackSolo`

```python
isTrackSolo(index: int) -> bool
```

*Returns whether the track at `index` is solo.*

### `isTrackSwapChannels`

```python
isTrackSwapChannels(index: int) -> bool
```

*Returns whether left and right channels are inverted for a particular*

### `linkChannelToTrack`

```python
linkChannelToTrack(channel: int,
    track: int,
    select: bool = False,) -> None
```

*Link the given channel to the given mixer track.*

### `linkTrackToChannel`

```python
linkTrackToChannel(mode: int) -> None
```

*Link a mixer track to a channel.*

### `muteTrack`

```python
muteTrack(index: int, value: int = -1) -> None
```

*Toggles whether the track at index is muted.*

### `remoteFindEventValue`

```python
remoteFindEventValue(index: int, flags: int = 0, /) -> float
```

*Returns event value.*

### `revTrackPolarity`

```python
revTrackPolarity(index: int, value: bool = False) -> None
```

*Inverts the polarity for a particular track.*

### `selectAll`

```python
selectAll() -> None
```

*Selects all tracks.*

### `selectTrack`

```python
selectTrack(index: int) -> None
```

*Toggles whether the track at `index` is selected.*

### `setActiveTrack`

```python
setActiveTrack(index: int) -> None
```

*Exclusively selects the mixer track at index.*

### `setEqBandwidth`

```python
setEqBandwidth(index: int, band: int, value: float) -> None
```

*Sets the bandwidth of the given band on the given track for the built-in*

### `setEqFrequency`

```python
setEqFrequency(index: int, band: int, value: float) -> None
```

*Sets the frequency of the given band on the given track for the built-in*

### `setEqGain`

```python
setEqGain(index: int, band: int, value: float) -> None
```

*Sets the gain of the given band on the given track for the built-in EQ.*

### `setRouteTo`

```python
setRouteTo(index: int,
    destIndex: int,
    value: bool,
    updateUI: bool = False,) -> None
```

*Route the track at `index` to the track at `destIndex`.*

### `setRouteToLevel`

```python
setRouteToLevel(index: int, destIndex: int, level: float) -> None
```

*Route the track at `index` to the track at `destIndex`, with the level*

### `setSlotColor`

```python
setSlotColor(index: int, slot: int, color: int) -> None
```

*Sets the color of a mixer track FX slot.*

### `setTrackColor`

```python
setTrackColor(index: int, color: int) -> None
```

*Sets the color of the track at `index`.*

### `setTrackName`

```python
setTrackName(index: int, name: str) -> None
```

*Sets the name of track at `index`*

### `setTrackNumber`

```python
setTrackNumber(trackNumber: int, flags: int = 0) -> None
```

*Selects the mixer track at `trackNumber`.*

### `setTrackPan`

```python
setTrackPan(index: int,
    pan: float,
    pickupMode: int = midi.PIM_None,) -> None
```

*Sets the pan of the track at `index`. Pan lies within the range*

### `setTrackStereoSep`

```python
setTrackStereoSep(index: int,
    pan: float,
    pickupMode: int = midi.PIM_None,) -> None
```

*Sets the stereo separation of the track at `index`. Stereo separation*

### `setTrackVolume`

```python
setTrackVolume(index: int,
    volume: float,
    pickupMode: int = midi.PIM_None,) -> None
```

*Sets the volume of the track at `index`. Volume lies within the range*

### `soloTrack`

```python
soloTrack(index: int, value: int = -1, mode: int = -1) -> None
```

*Toggles whether the track at index is solo.*

### `swapTrackChannels`

```python
swapTrackChannels(index: int, value: bool = False) -> None
```

*Toggle whether left and right channels are swapped for the mixer track at*

### `trackCount`

```python
trackCount() -> int
```

*Returns the number of tracks available on the mixer.*

### `trackNumber`

```python
trackNumber() -> int
```

*Returns the index of the first currently selected mixer track.*

### references/api-playlist.md

# Playlist Module API Reference

**Total Functions:** 41

## Table of Contents

### Track Info
- [trackCount](#trackcount)
- [getTrackName](#gettrackname)
- [setTrackName](#settrackname)
- [getTrackColor](#gettrackcolor)
- [setTrackColor](#settrackcolor)

### Selection
- [selectAll](#selectall)
- [deselectAll](#deselectall)
- [selectTrack](#selecttrack)
- [isTrackSelected](#istrackselected)

### Mute/Solo
- [muteTrack](#mutetrack)
- [isTrackMuted](#istrackmuted)
- [soloTrack](#solotrack)
- [isTrackSolo](#istracksolo)
- [muteTrackLock](#mutetracklock)
- [isTrackMuteLock](#istrackmuteLock)

### Live Mode
- [getLiveStatus](#getlivestatus)
- [getLiveBlockStatus](#getliveblockstatus)
- [getLiveBlockColor](#getliveblockcolor)
- [triggerLiveClip](#triggerliveclip)
- [refreshLiveClips](#refreshliveclips)

### Loop/Trigger
- [getLiveLoopMode](#getliveloopmode)
- [incLiveLoopMode](#incliveloopmode)
- [getLiveTriggerMode](#getlivetriggermode)
- [incLiveTrigMode](#inclivetrigmode)
- [getLiveTrigSnap](#getlivetrigsnap)
- [incLiveTrigSnap](#inclivetrigsnap)
- [getLivePosSnap](#getlivepossnap)
- [incLivePosSnap](#inclivepossnap)

### Position/Display
- [getVisTimeBar](#getvistimebar)
- [getVisTimeStep](#getvistimestep)
- [getVisTimeTick](#getvistimetick)
- [getDisplayZone](#getdisplayzone)
- [liveDisplayZone](#livedisplayzone)
- [lockDisplayZone](#lockdisplayzone)
- [scrollTo](#scrollto)

### Performance
- [getPerformanceModeState](#getperformancemodestate)
- [getTrackActivityLevel](#gettrackactivitylevel)
- [getTrackActivityLevelVis](#gettrackactivitylevelvis)

### Time
- [getSongStartTickPos](#getsongstarttickpos)
- [liveBlockNumToTime](#liveblocknumtotime)
- [liveTimeToBlockNum](#livetimetoblocknum)

---

## Track Info

### `trackCount`

```python
trackCount() -> int
```

*Returns the number of tracks on the playlist.*

### `getTrackName`

```python
getTrackName(index: int) -> str
```

*Returns the name of the track at `index`*

### `setTrackName`

```python
setTrackName(index: int, name: str) -> None
```

*Sets the name of the track at `index`*

### `getTrackColor`

```python
getTrackColor(index: int) -> int
```

*Returns the color of the track at `index`*

### `setTrackColor`

```python
setTrackColor(index: int, color: int) -> None
```

*Sets the color of the track at `index`*

---

## Selection

### `selectAll`

```python
selectAll() -> None
```

*Select all tracks on the playlist*

### `deselectAll`

```python
deselectAll() -> None
```

*Deselect all tracks on the playlist*

### `selectTrack`

```python
selectTrack(index: int) -> None
```

*Toggle whether the track at `index` is selected. A deselected track will*

### `isTrackSelected`

```python
isTrackSelected(index: int) -> bool
```

*Returns whether the track at `index` is selected*

---

## Mute/Solo

### `muteTrack`

```python
muteTrack(index: int, value: int = -1) -> None
```

*Toggle whether the track at `index` is muted. An unmuted track will become*

### `isTrackMuted`

```python
isTrackMuted(index: int,) -> bool
```

*Returns whether the track at `index` is muted*

### `soloTrack`

```python
soloTrack(index: int, value: int = -1, inGroup: bool = False) -> None
```

*Toggle whether the track at `index` is solo. An unsolo track will become*

### `isTrackSolo`

```python
isTrackSolo(index: int) -> bool
```

*Returns whether the track at `index` is solo*

### `muteTrackLock`

```python
muteTrackLock(index: int) -> None
```

*Toggle whether the track at `index`'s mute status is locked (meaning that*

### `isTrackMuteLock`

```python
isTrackMuteLock(index: int) -> bool
```

*Returns whether the mute status of the track at `index` is locked (meaning*

---

## Live Mode

### `getLiveStatus`

```python
getLiveStatus(index: int, mode: int = midi.LB_Status_Default) -> int
```

*Returns the live status for track at `index`.*

### `getLiveBlockStatus`

```python
getLiveBlockStatus(index: int,
    blockNum: int,
    mode: int = midi.LB_Status_Default,) -> int
```

*Returns the live block status for block `blockNum` within the track at*

### `getLiveBlockColor`

```python
getLiveBlockColor(index: int, blockNum: int) -> int
```

*Returns the color for block `blockNum` within the track at `index`.*

### `triggerLiveClip`

```python
triggerLiveClip(index: int,
    subNum: int,
    flags: int,
    velocity: int = -1,) -> None
```

*Triggers live clip for track at `index` and for block `subNum`.*

### `refreshLiveClips`

```python
refreshLiveClips(*args) -> None
```

*Refresh live clips for track at `index`.*

---

## Loop/Trigger

### `getLiveLoopMode`

```python
getLiveLoopMode(index: int) -> int
```

*Get the loop mode of the given track.*

### `incLiveLoopMode`

```python
incLiveLoopMode(index: int, value: int) -> None
```

*Increase live loop mode for track at `index`.*

### `getLiveTriggerMode`

```python
getLiveTriggerMode(index: int) -> int
```

*Get the trigger mode of the given track.*

### `incLiveTrigMode`

```python
incLiveTrigMode(index: int, value: int) -> None
```

*Increase live trigger mode for track at `index`.*

### `getLiveTrigSnap`

```python
getLiveTrigSnap(index: int) -> int
```

*Get the trigger sync mode of the given track.*

### `incLiveTrigSnap`

```python
incLiveTrigSnap(index: int, value: int) -> None
```

*Increase live trigger snap for track at `index`.*

### `getLivePosSnap`

```python
getLivePosSnap(index: int) -> int
```

*Get the position sync mode of the given track.*

### `incLivePosSnap`

```python
incLivePosSnap(index: int, value: int) -> None
```

*Increase live position snap for track at `index`.*

---

## Position/Display

### `getVisTimeBar`

```python
getVisTimeBar() -> int
```

*Returns the current bar number, as shown in the song position panel. See*

### `getVisTimeStep`

```python
getVisTimeStep() -> int
```

*Returns the step number within the song, as shown in the song position*

### `getVisTimeTick`

```python
getVisTimeTick() -> int
```

*Returns the tick number within the song, as shown in the song position*

### `getDisplayZone`

```python
getDisplayZone() -> int
```

*Returns the current display zone in the playlist or zero if none.*

### `liveDisplayZone`

```python
liveDisplayZone(left: int,
    top: int,
    right: int,
    bottom: int,
    duration: int = 0,) -> None
```

*Set the display zone in the playlist to the specified co-ordinates. Use the*

### `lockDisplayZone`

```python
lockDisplayZone(index: int, value: int) -> None
```

*Lock display zone at `index`.*

### `scrollTo`

```python
scrollTo(a: int, b: int, c: int, d: int) -> None
```

*Scroll to the given location?*

---

## Performance

### `getPerformanceModeState`

```python
getPerformanceModeState() -> bool
```

*Returns whether FL Studio's performance mode is enabled.*

### `getTrackActivityLevel`

```python
getTrackActivityLevel(index: int) -> float
```

*Returns the activity level of the track at `index`. This value is either*

### `getTrackActivityLevelVis`

```python
getTrackActivityLevelVis(index: int) -> float
```

*Returns the visual activity level of the track at `index`. This value is a*

---

## Time

### `getSongStartTickPos`

```python
getSongStartTickPos() -> int
```

*Returns the number of ticks before the "song start" marker (which marks the*

### `liveBlockNumToTime`

```python
liveBlockNumToTime(index: int) -> int
```

*Returns the number of ticks before the live block marker at `index`.*

### `liveTimeToBlockNum`

```python
liveTimeToBlockNum(time: int) -> int
```

*Returns the block number that a time (in ticks) is associated with in live*

### references/api-plugins.md

# Plugins Module API Reference

## Table of Contents

### Plugin Info
- [isValid](#isvalid)
- [getPluginName](#getpluginname)
- [getName](#getname)
- [getColor](#getcolor)

### Parameters
- [getParamCount](#getparamcount)
- [getParamName](#getparamname)
- [getParamValue](#getparamvalue)
- [getParamValueString](#getparamvaluestring)
- [setParamValue](#setparamvalue)

### Presets
- [getPresetCount](#getpresetcount)
- [nextPreset](#nextpreset)
- [prevPreset](#prevpreset)

### Pads
- [getPadInfo](#getpadinfo)

**Total Functions:** 13

---

## Plugin Info

### `isValid`

```python
isValid(index: int,
    slotIndex: int = -1,
    useGlobalIndex: bool = False,) -> bool
```

*Returns whether there is a valid plugin at `index`/`slotIndex`.*

### `getPluginName`

```python
getPluginName(index: int,
    slotIndex: int = -1,
    userName: bool = False,
    useGlobalIndex: bool = False,) -> str
```

*Returns the name of the plugin at `index`/slotIndex`. This returns the*

### `getName`

```python
getName(index: int,
    slotIndex: int = -1,
    flag: int = midi.FPN_Param,
    paramIndex: int = 0,
    useGlobalIndex: bool = False,) -> str
```

*Returns various names for parts of plugins for the plugin at*

### `getColor`

```python
getColor(index: int,
    slotIndex: int = -1,
    flag: int = midi.GC_BackgroundColor,
    useGlobalIndex: bool = False,) -> int
```

*Returns various plugin color parameter values for the plugin at*

---

## Parameters

### `getParamCount`

```python
getParamCount(index: int,
    slotIndex: int = -1,
    useGlobalIndex: bool = False,) -> int
```

*Returns the number of parameters that a plugin has.*

### `getParamName`

```python
getParamName(paramIndex: int,
    index: int,
    slotIndex: int = -1,
    useGlobalIndex: bool = False,) -> str
```

*Returns the name of the parameter at `paramIndex` for the plugin at*

### `getParamValue`

```python
getParamValue(paramIndex: int,
    index: int,
    slotIndex: int = -1,
    useGlobalIndex: bool = False,) -> float
```

*Returns the value of the parameter at `paramIndex` for the plugin at*

### `getParamValueString`

```python
getParamValueString(paramIndex: int,
    index: int,
    slotIndex: int = -1,
    pickupMode: int = midi.PIM_None,
    useGlobalIndex: bool = False,) -> str
```

*Returns a string value of the parameter at `paramIndex` for the plugin at*

### `setParamValue`

```python
setParamValue(value: float,
    paramIndex: int,
    index: int,
    slotIndex: int = -1,
    pickupMode: int = 0,
    useGlobalIndex: bool = False,) -> None
```

*Sets the value of the parameter at `paramIndex` for the plugin at*

---

## Presets

### `getPresetCount`

```python
getPresetCount(index: int,
    slotIndex: int = -1,
    useGlobalIndex: bool = False,) -> int
```

*Returns the number of presets available for the selected plugin.*

### `nextPreset`

```python
nextPreset(index: int,
    slotIndex: int = -1,
    useGlobalIndex: bool = False,) -> None
```

*Navigate to the next preset for plugin at `index`/`slotIndex`.*

### `prevPreset`

```python
prevPreset(index: int,
    slotIndex: int = -1,
    useGlobalIndex: bool = False,) -> None
```

*Navigate to the previous preset for plugin at `index`/`slotIndex`.*

---

## Pads

### `getPadInfo`

```python
getPadInfo(chanIndex: int,
    slotIndex: int = -1,
    paramOption: int = 0,
    paramIndex: int = -1,
    useGlobalIndex: bool = False,) -> int
```

*Returns info about drum pads.*

### references/api-screen-launchmap.md

# Screen & LaunchMapPages Module API Reference

## Table of Contents

### Screen Module (9 functions) - AKAI Fire Display
- [init](#init) / [setup](#setup) / [deInit](#deinit) / [update](#update)
- [addMeter](#addmeter) / [addTextLine](#addmeter) / [animateText](#animatetext) / [blank](#animatetext) / [displayBar](#animatetext)
- [displayText](#displaytext) / [displayTimedText](#displaytimedtext)
- [drawRect](#drawrect) / [drawText](#drawrect) / [eraseRect](#drawrect) / [fillRect](#drawrect)

### LaunchMapPages Module (12 functions)
- [init](#init-1) / [length](#length)
- [checkMapForHiddenItem](#checkmapforhiddenitem) / [createOverlayMap](#createoverlaymap)
- [getMapCount](#getmapcount) / [getMapItemAftertouch](#getmapitemaftertouch) / [getMapItemChannel](#getmapitemchannel) / [getMapItemColor](#getmapitemcolor)
- [processMapItem](#processmapitem) / [releaseMapItem](#releasemapitem)
- [setMapItemTarget](#setmapitemtarget) / [updateMap](#updatemap)

---

## SCREEN Module

**Total Functions:** 9

### `addMeter`

```python
addMeter(*args) -> None:
    ...


def addTextLine(text: str, line: int, /) -> None
```

*Add text to a line on the screen?*

### `animateText`

```python
animateText(*args) -> None:
    ...


def blank(*args) -> None:
    ...


def displayBar(zero: int, vertical_position: int, text: str, value, bipolar) -> None
```

*Unsure (undocumented)*

### `deInit`

```python
deInit() -> None
```

*De-initialize the screen of the AKAI Fire*

### `displayText`

```python
displayText(font: int,
    justification: int,
    text_row: int,
    text: str,
    check_if_same: bool,
    display_time: int,) -> None
```

*Unsure (undocumented), but probably displays text on the Akai Fire*

### `displayTimedText`

```python
displayTimedText(text: str, text_row: int) -> None
```

*Unsure (undocumented), but probably displays text for a limited time*

### `drawRect`

```python
drawRect(*args) -> None:
    ...


def drawText(*args) -> None:
    ...


def eraseRect(*args) -> None:
    ...


def fillRect(
    start_x: int,
    start_y: int,
    end_x: int,
    end_y: int,
    value: int,
    /,) -> None
```

*Draw a filled rectangle to the given position on the screen.*

### `init`

```python
init(display_width: int,
    display_height: int,
    text_row_height: int,
    font_size: int,
    value_a: int,
    value_b: int,
    /,) -> None
```

*Initialize the screen of the AKAI Fire*

### `setup`

```python
setup(sysex_header: int,
    screen_active_timeout: int,
    screen_auto_timeout: int,
    text_scroll_pause: int,
    text_scroll_speed: int,
    text_display_time: int,
    /,) -> None
```

*Set up the AKAI Fire screen.*

### `update`

```python
update() -> None
```

*Notify the Fire that it should update its screen contents*

---

## LAUNCHMAPPAGES Module

**Total Functions:** 12

### `checkMapForHiddenItem`

```python
checkMapForHiddenItem() -> None
```

*Checks for launchpad hidden item???*

### `createOverlayMap`

```python
createOverlayMap(offColor: int,
    onColor: int,
    width: int,
    height: int,) -> None
```

*Creates an overlay map.*

### `getMapCount`

```python
getMapCount(index: int) -> int
```

*Returns the number of items in page at `index`.*

### `getMapItemAftertouch`

```python
getMapItemAftertouch(index: int, itemIndex: int) -> int
```

*Returns the aftertouch for item at `itemIndex` on page at `index`.*

### `getMapItemChannel`

```python
getMapItemChannel(index: int, itemIndex: int) -> int
```

*Returns the channel for item at `itemIndex` on page at `index`.*

### `getMapItemColor`

```python
getMapItemColor(index: int, itemIndex: int) -> int
```

*Returns item color of `itemIndex` in map `index`.*

### `init`

```python
init(deviceName: str, width: int, height: int) -> None
```

*Initialise launchmap pages.*

### `length`

```python
length() -> int
```

*Returns launchmap pages length.*

### `processMapItem`

```python
processMapItem(eventData: FlMidiMsg,
    index: int,
    itemIndex: int,
    velocity: int,) -> None
```

*Process map item at `itemIndex` of page at `index`*

### `releaseMapItem`

```python
releaseMapItem(eventData: FlMidiMsg, index: int) -> None
```

*Release map item at `itemIndex` of page at `index`.*

### `setMapItemTarget`

```python
setMapItemTarget(index: int, itemIndex: int, target: int) -> int
```

*Set target for item at `itemIndex` of page at `index`.*

### `updateMap`

```python
updateMap(index: int) -> None
```

*Updates launchmap page at `index`.*

### references/api-transport.md

# Transport Module API Reference

**Total Functions:** 20

## Table of Contents

1. [`continuousMove`](#continuousmove)
2. [`continuousMovePos`](#continuousmovepos)
3. [`fastForward`](#fastforward)
4. [`getHWBeatLEDState`](#gethwbeatledstate)
5. [`getLoopMode`](#getloopmode)
6. [`getSongLength`](#getsonglength)
7. [`getSongPos`](#getsongpos)
8. [`getSongPosHint`](#getsongposhint)
9. [`globalTransport`](#globaltransport)
10. [`isPlaying`](#isplaying)
11. [`isRecording`](#isrecording)
12. [`markerJumpJog`](#markerjumpjog)
13. [`markerSelJog`](#markerseljog)
14. [`record`](#record)
15. [`rewind`](#rewind)
16. [`setLoopMode`](#setloopmode)
17. [`setPlaybackSpeed`](#setplaybackspeed)
18. [`setSongPos`](#setsongpos)
19. [`start`](#start)
20. [`stop`](#stop)

### `continuousMove`

```python
continuousMove(speed: int, startStop: int) -> None
```

*Sets playback speed, allowing a scrub-like functionality.*

### `continuousMovePos`

```python
continuousMovePos(speed: int, startStop: int) -> None
```

*Sets playback speed, allowing a scrub-like functionality.*

### `fastForward`

```python
fastForward(startStop: int, flags: int = midi.GT_All) -> None
```

*Fast-forwards the playback position.*

### `getHWBeatLEDState`

```python
getHWBeatLEDState() -> int
```

*Returns the state of the beat indicator.*

### `getLoopMode`

```python
getLoopMode() -> int
```

*Returns the current looping mode.*

### `getSongLength`

```python
getSongLength(mode: int) -> int
```

*Returns the total length of the song.*

### `getSongPos`

```python
getSongPos(mode: Literal[-1] = -1) -> float:
    ...


@overload
def getSongPos(mode: Literal[0, 1, 2, 3, 4, 5]) -> int:
    ...


def getSongPos(mode: int = -1) -> 'float | int'
```

*Returns the playback position.*

### `getSongPosHint`

```python
getSongPosHint() -> str
```

*Returns a hint for the current playback position in .*

### `globalTransport`

```python
globalTransport(command: int,
    value: int,
    pmeflags: int = midi.PME_System,
    flags=midi.GT_All,) -> int
```

*Used as a generic way to run transport commands if a specific function*

### `isPlaying`

```python
isPlaying() -> bool
```

*Returns `True` if playback is currently occurring.*

### `isRecording`

```python
isRecording() -> bool
```

*Returns whether recording is enabled.*

### `markerJumpJog`

```python
markerJumpJog(value: int, flags: int = midi.GT_All) -> None
```

*Jump to a marker position, where `value` is an delta (increment) value.*

### `markerSelJog`

```python
markerSelJog(value: int, flags: int = midi.GT_All) -> None
```

*Select a marker, where `value` is an delta (increment) value.*

### `record`

```python
record() -> None
```

*Toggles recording.*

### `rewind`

```python
rewind(startStop: int, flags: int = midi.GT_All) -> None
```

*Rewinds the playback position.*

### `setLoopMode`

```python
setLoopMode() -> None
```

*Toggles the looping mode between pattern and song.*

### `setPlaybackSpeed`

```python
setPlaybackSpeed(speedMultiplier: float) -> None
```

*Sets a playback speed multiplier.*

### `setSongPos`

```python
setSongPos(position: float, mode: Literal[-1] = -1) -> None:
    ...


@overload
def setSongPos(position: int, mode: Literal[0, 1, 2, 3, 4, 5]) -> None:
    ...


def setSongPos(position: 'float | int', mode: int = -1) -> None
```

*Sets the playback position.*

### `start`

```python
start() -> None
```

*Start or pause playback (play/pause).*

### `stop`

```python
stop() -> None
```

*Stop playback.*

### references/api-ui-general.md

# UI & General Module API Reference

## Table of Contents

### UI Module (71 functions)

- **Window Control:** showWindow, hideWindow, getVisible, getFocused, setFocused, nextWindow, selectWindow, closeAllMenu
- **Navigation:** jog, jog2, moveJog, up, down, left, right, next, previous
- **Clipboard:** copy, cut, paste, delete, insert
- **Zoom:** horZoom, verZoom
- **Browser:** navigateBrowser, navigateBrowserMenu, navigateBrowserTabs, toggleBrowserNode, previewBrowserMenuItem, selectBrowserMenuItem, isBrowserAutoHide, setBrowserAutoHide
- **Popup:** closeActivePopupMenu, isInPopupMenu
- **Snap:** getSnapMode, setSnapMode, snapMode, snapOnOff
- **Display Rectangles:** crDisplayRect, miDisplayRect, miDisplayDockRect
- **Hint:** getHintMsg, setHintMsg, getHintValue
- **Info:** getProgTitle, getFocusedFormCaption, getFocusedFormID, getFocusedNodeCaption, getFocusedNodeFileType, getFocusedPluginName
- **State:** isClosing, isLoopRecEnabled, isMetronomeEnabled, isPrecountEnabled, isStartOnInputEnabled, getStepEditMode, setStepEditMode, getTimeDispMin, setTimeDispMin
- **Strip:** strip, stripHold, stripJog
- **Audio:** launchAudioEditor, openEventEditor
- **Version:** getVersion
- **Keys:** enter, escape, no, yes
- **Scroll:** scrollWindow
- **Notification:** showNotification

### General Module (24 functions)

- **Undo System:** undo, undoUp, undoDown, undoUpDown, saveUndo, restoreUndo, restoreUndoLevel
- **History:** getUndoHistoryCount, setUndoHistoryCount, getUndoHistoryLast, setUndoHistoryLast, getUndoHistoryPos, setUndoHistoryPos, getUndoLevelHint
- **State:** getChangedFlag, safeToEdit
- **Timing:** getRecPPB, getRecPPQ
- **Version:** getVersion
- **Score:** clearLog, dumpScoreLog
- **Events:** processRECEvent
- **Audio:** getPrecount, getUseMetronome

---

## UI Module

**Total Functions:** 71

### `closeActivePopupMenu`

```python
closeActivePopupMenu() -> None
```

*Closes a currently-open popup menu (for example a rick-click or drop-down*

### `closeAllMenu`

```python
closeAllMenu() -> None
```

*Close all visible windows, except for the most recently-used FL Studio*

### `copy`

```python
copy() -> int
```

*Copy the selection.*

### `crDisplayRect`

```python
crDisplayRect(left: int,
    top: int,
    right: int,
    bottom: int,
    duration: int,
    flags: int = 0,) -> None
```

*Displays a selection rectangle on the channel rack.*

### `cut`

```python
cut() -> int
```

*Cut the selection.*

### `delete`

```python
delete() -> int
```

*Press the delete key.*

### `down`

```python
down(value: int = 1) -> int
```

*Press the down arrow key.*

### `enter`

```python
enter() -> int
```

*Press the enter key.*

### `escape`

```python
escape() -> int
```

*Press the escape key.*

### `getFocused`

```python
getFocused(index: int) -> bool
```

*Returns whether an FL Studio window is focused (meaning it is the currently*

### `getFocusedFormCaption`

```python
getFocusedFormCaption() -> str
```

*Returns the caption (title) of the focused FL Studio window. This isn't*

### `getFocusedFormID`

```python
getFocusedFormID() -> int
```

*Returns ID of the focused window.*

### `getFocusedNodeCaption`

```python
getFocusedNodeCaption() -> str
```

*Returns the filename associated with the currently selected item in the*

### `getFocusedNodeFileType`

```python
getFocusedNodeFileType() -> int
```

*Returns a value based on the type of the selected file in the browser.*

### `getFocusedPluginName`

```python
getFocusedPluginName() -> str
```

*Returns the plugin name for the active window if it is a plugin, otherwise*

### `getHintMsg`

```python
getHintMsg() -> str
```

*Returns the current message in FL Studio's hint panel.*

### `getHintValue`

```python
getHintValue(value: int, max: int) -> str
```

*Returns `value/max` as a percentage.*

### `getProgTitle`

```python
getProgTitle() -> str
```

*Returns the title of the FL Studio window.*

### `getSnapMode`

```python
getSnapMode() -> int
```

*Returns the current snap mode.*

### `getStepEditMode`

```python
getStepEditMode() -> bool
```

*Returns the value of the "step edit mode" within FL Studio.*

### `getTimeDispMin`

```python
getTimeDispMin() -> bool
```

*Returns `True` when the song position panel is displaying time, rather*

### `getVersion`

```python
getVersion(mode: Literal[0, 1, 2, 3]) -> int:
    ...


@overload
def getVersion(mode: Literal[4, 5, 6] = 4) -> str:
    ...


def getVersion(mode: int = 4) -> 'str | int'
```

*Returns the version number of FL Studio.*

### `getVisible`

```python
getVisible(index: int) -> bool
```

*Returns whether an FL Studio window is currently open.*

### `hideWindow`

```python
hideWindow(index: int) -> None
```

*Hides an FL Studio window specified by `index`.*

### `horZoom`

```python
horZoom(value: int) -> int
```

*Zoom horizontally by `value`.*

### `insert`

```python
insert() -> int
```

*Press the insert key.*

### `isBrowserAutoHide`

```python
isBrowserAutoHide() -> bool
```

*Returns whether the browser is set to auto-hide.*

### `isClosing`

```python
isClosing() -> bool
```

*Returns `True` when FL Studio is closing.*

### `isInPopupMenu`

```python
isInPopupMenu() -> bool
```

*Returns `True` when a popup menu is open (for example a right-click or*

### `isLoopRecEnabled`

```python
isLoopRecEnabled() -> bool
```

*Returns whether loop recording is enabled.*

### `isMetronomeEnabled`

```python
isMetronomeEnabled() -> bool
```

*Returns whether the metronome is enabled.*

### `isPrecountEnabled`

```python
isPrecountEnabled() -> bool
```

*Returns whether precount is enabled.*

### `isStartOnInputEnabled`

```python
isStartOnInputEnabled() -> bool
```

*Returns whether start on input is enabled.*

### `jog`

```python
jog(value: int) -> int
```

*Jog control. Used to map a jog wheel to selections.*

### `jog2`

```python
jog2(value: int) -> int
```

*Alternate jog control. Used to map a jog wheel to relocate.*

### `launchAudioEditor`

```python
launchAudioEditor(reuse: int,
    filename: str,
    index: int,
    preset: str,
    presetGUID: str,) -> int
```

*Launches an audio editor for track at `index` and returns the state of*

### `left`

```python
left(value: int = 1) -> int
```

*Press the left arrow key.*

### `miDisplayDockRect`

```python
miDisplayDockRect(start: int,
    length: int,
    dock_side: int,
    time: int,) -> None
```

*Display a red guide rectangle on the mixer, but contained to one side of*

### `miDisplayRect`

```python
miDisplayRect(start: int,
    end: int,
    duration: int,
    flags: int = 0,) -> None
```

*Displays a selection rectangle on the mixer.*

### `moveJog`

```python
moveJog(value: int) -> int
```

*Used to relocate items with a jog control.*

### `navigateBrowser`

```python
navigateBrowser(direction: int, shiftHeld: bool) -> str
```

*Navigates through the browser. `direction` can be 0 for previous*

### `navigateBrowserMenu`

```python
navigateBrowserMenu(direction: int, shiftHeld: bool) -> str
```

*Navigates through the browser. `direction` can be 0 for previous*

### `navigateBrowserTabs`

```python
navigateBrowserTabs(direction: int) -> str
```

*Navigates between browser tabs, returning the name of the newly selected*

### `next`

```python
next() -> int
```

*Move selection to next element.*

### `nextWindow`

```python
nextWindow() -> int
```

*Switch to the next window.*

### `no`

```python
no() -> int
```

*Press the n key.*

### `openEventEditor`

```python
openEventEditor(eventId: int,
    mode: int,
    newWindow: bool = False,) -> int
```

*Launches an event editor for `eventId`.*

### `paste`

```python
paste() -> int
```

*Paste the selection.*

### `previewBrowserMenuItem`

```python
previewBrowserMenuItem() -> None
```

*Preview the highlighted item in the browser.*

### `previous`

```python
previous() -> int
```

*Move selection to previous element.*

### `right`

```python
right(value: int = 1) -> int
```

*Press the right arrow key.*

### `scrollWindow`

```python
scrollWindow(index: int, value: int, directionFlag: int = 0) -> None
```

*Scrolls on the window specified by `index`. Value is index for whatever is*

### `selectBrowserMenuItem`

```python
selectBrowserMenuItem() -> None
```

*Selects the currently highlighted browser menu item, which is the*

### `selectWindow`

```python
selectWindow(shift: bool) -> int
```

*Switch to the next window, like pressing the `Tab` key. If `shift` is*

### `setBrowserAutoHide`

```python
setBrowserAutoHide(value: bool) -> None
```

*Toggle whether the browser is set to auto-hide.*

### `setFocused`

```python
setFocused(index: int) -> None
```

*Sets which FL Studio window should be focused (meaning it is the currently*

### `setHintMsg`

```python
setHintMsg(msg: str) -> None
```

*Sets the current hint message in FL Studio's hint panel to `msg`.*

### `setSnapMode`

```python
setSnapMode(value: int) -> None
```

*Set the snap mode using an absolute value.*

### `setStepEditMode`

```python
setStepEditMode(newValue: bool) -> None
```

*Sets the value of the "step edit mode" within FL Studio.*

### `setTimeDispMin`

```python
setTimeDispMin() -> None
```

*Toggles whether the song position panel is displaying time or bar and*

### `showNotification`

```python
showNotification(notificationId: int) -> None
```

*Show a notification to the user, which is chosen from a set of notification*

### `showWindow`

```python
showWindow(index: int) -> None
```

*Shows an FL Studio window specified by `index`.*

### `snapMode`

```python
snapMode(value: int) -> int
```

*Changes the snap mode, by shifting it by `value` in the list of modes.*

### `snapOnOff`

```python
snapOnOff() -> int
```

*Toggle whether snapping is enabled globally.*

### `strip`

```python
strip(value: int) -> int
```

*Used by touch-sensitive strip controls.*

### `stripHold`

```python
stripHold(value: int) -> int
```

*Touch-sensitive strip in hold mode.*

### `stripJog`

```python
stripJog(value: int) -> int
```

*Touch-sensitive strip in jog mode.*

### `toggleBrowserNode`

```python
toggleBrowserNode(value: int = -1) -> None
```

*Toggle whether the browser node is expanded.*

### `up`

```python
up(value: int = 1) -> int
```

*Press the up arrow key.*

### `verZoom`

```python
verZoom(value: int) -> int
```

*Zoom vertically by `value`.*

### `yes`

```python
yes() -> int
```

*Press the y key.*

---

## General Module

**Total Functions:** 24

### `clearLog`

```python
clearLog() -> None
```

*Clear the score log.*

### `dumpScoreLog`

```python
dumpScoreLog(time: int, silent: bool = False) -> None
```

*Write recently played MIDI to the selected pattern.*

### `getChangedFlag`

```python
getChangedFlag() -> int
```

*Returns whether a project has been changed since the last save.*

### `getPrecount`

```python
getPrecount() -> bool
```

*Returns whether precount before recording is enabled.*

### `getRecPPB`

```python
getRecPPB() -> int
```

*Returns the current timebase (PPQN) multiplied by the number of beats in a*

### `getRecPPQ`

```python
getRecPPQ() -> int
```

*Returns the current timebase (PPQN), which represents the number of ticks*

### `getUndoHistoryCount`

```python
getUndoHistoryCount() -> int
```

*Returns the total number of items that have ever been added to the undo*

### `getUndoHistoryLast`

```python
getUndoHistoryLast() -> int
```

*Returns the current position in the undo history. The most recent position*

### `getUndoHistoryPos`

```python
getUndoHistoryPos() -> int
```

*Returns the length of the undo history.*

### `getUndoLevelHint`

```python
getUndoLevelHint() -> str
```

*Returns a fraction-like string that shows the position in the undo*

### `getUseMetronome`

```python
getUseMetronome() -> bool
```

*Returns whether the metronome is active.*

### `getVersion`

```python
getVersion() -> int
```

*Returns MIDI Scripting API version number. Note that this is the API*

### `processRECEvent`

```python
processRECEvent(eventId: int, value: int, flags: int) -> int
```

*Processes a REC event, usually changing an automatable value.*

### `restoreUndo`

```python
restoreUndo() -> int
```

*Undo-redo toggle. This behaves in the same way as `undo()`.*

### `restoreUndoLevel`

```python
restoreUndoLevel(level: int) -> int
```

*Undo-redo toggle. This behaves in the same way as `undo()`.*

### `safeToEdit`

```python
safeToEdit() -> bool
```

*Returns whether it is currently safe to perform edit operations in FL*

### `saveUndo`

```python
saveUndo(undoName: str, flags: int, update: bool = True) -> None
```

*Save an undo point into FL Studio's history.*

### `setUndoHistoryCount`

```python
setUndoHistoryCount(value: int) -> None
```

*Removes old elements from the undo history, leaving only the latest*

### `setUndoHistoryLast`

```python
setUndoHistoryLast(index: int, /) -> None
```

*Sets the position in the undo history, where `index = 0` is the most*

### `setUndoHistoryPos`

```python
setUndoHistoryPos(index: int) -> None
```

*Removes recent elements from the undo history, leaving only the earliest*

### `undo`

```python
undo() -> int
```

*Perform an undo toggle, much like pressing Ctrl+Z. If the position in the*

### `undoDown`

```python
undoDown() -> int
```

*Move down in the undo history. This is much like redo in most programs.*

### `undoUp`

```python
undoUp() -> int
```

*Move up in the undo history. This is much like undo in most programs.*

### `undoUpDown`

```python
undoUpDown(value: int) -> int
```

*Move in the undo history by delta `value`.*

### references/api-utils-constants.md

# Utils, Constants & MIDI Reference

## Table of Contents

- [Utils Module (21 functions)](#utils-module-21-functions)
  - [Color](#color)
    - [ColorToRGB](#colortorgb)
    - [RGBToColor](#rgbtocolor)
    - [FadeColor](#fadecolor)
    - [LightenColor](#lightencolor)
    - [HSVtoRGB](#hsvtorgb)
    - [RGBToHSV](#rgbtohsv)
    - [RGBToHSVColor](#rgbtohsvcolor)
  - [Math](#math)
    - [Limited](#limited)
    - [Sign](#sign)
    - [SignOf](#signof)
    - [InterNoSwap](#internoswap)
    - [DivModU](#divmodu)
    - [SwapInt](#swapint)
  - [Geometry](#geometry)
    - [OffsetRect](#offsetrect)
    - [RectOverlap](#rectoverlap)
    - [RectOverlapEqual](#rectoverlapequal)
  - [Music](#music)
    - [GetNoteName](#getnotename)
    - [VolTodB](#voltodb)
  - [Formatting](#formatting)
    - [Zeros](#zeros)
    - [Zeros_Strict](#zeros_strict)
    - [KnobAccelToRes2](#knobacceltores2)
- [Constants and Flags](#constants-and-flags)
  - [Time Units (transport.getSongPos modes)](#time-units-transportgetsongpos-modes)
  - [Loop Modes](#loop-modes)
  - [Start/Stop Options](#startstop-options)
  - [MIDI Status Codes](#midi-status-codes)
  - [PME Flags](#pme-flags)
  - [Undo Flags](#undo-flags)
- [MIDI Reference Tables](#midi-reference-tables)
  - [MIDI CC Numbers](#midi-cc-numbers)
  - [Note Number Reference](#note-number-reference)
  - [Velocity Reference](#velocity-reference)

---

## Utils Module (21 functions)

**Total Functions:** 21

### Color

#### `ColorToRGB`

```python
ColorToRGB(Color: int) -> 'tuple[int, int, int]'
```

*Convert an integer color to an RGB tuple that uses range 0-255.*

#### `RGBToColor`

```python
RGBToColor(R: int, G: int, B: int) -> int
```

*convert an RGB set to an integer color. values must be 0-255*

#### `FadeColor`

```python
FadeColor(StartColor: int, EndColor: int, Value: float) -> int
```

*Fade between two colors*

#### `LightenColor`

```python
LightenColor(Color: int, Value: float) -> int
```

*Lighten a color by a certain amount*

#### `HSVtoRGB`

```python
HSVtoRGB(H: float, S: float, V: float) -> 'tuple[float, float, float]'
```

*Convert an HSV color to an RGB color*

#### `RGBToHSV`

```python
RGBToHSV(R: float, G: float, B: float) -> 'tuple[float, float, float]'
```

*Convert an RGB color to a HSV color*

#### `RGBToHSVColor`

```python
RGBToHSVColor(Color: int) -> 'tuple[float, float, float]'
```

*Convert an RGB color to a HSV color*

### Math

#### `Limited`

```python
Limited(Value: float, Min: float, Max: float) -> float
```

*Limit a value to within the range `Min` - `Max`*

#### `Sign`

```python
Sign(value: 'float | int') -> int
```

*Equivalent to `SignOf()`*

#### `SignOf`

```python
SignOf(value: 'float | int') -> int
```

*Return the sign of a numerical value*

#### `InterNoSwap`

```python
InterNoSwap(X, A, B) -> bool
```

*Returns whether A <= X <= B, ie. whether X lies between A and B*

#### `DivModU`

```python
DivModU(A: int, B: int) -> 'tuple[int, int]'
```

*Return integer division and modulus*

#### `SwapInt`

```python
SwapInt(A, B) -> None
```

*Given A and B, return B and A*

### Geometry

#### `OffsetRect`

```python
OffsetRect(R: TRect, dx: int, dy: int) -> None
```

*Offset a rectangle by `dx` and `dy`*

#### `RectOverlap`

```python
RectOverlap(R1: TRect, R2: TRect) -> bool
```

*Returns whether two rectangles are overlapping*

#### `RectOverlapEqual`

```python
RectOverlapEqual(R1: TRect, R2: TRect) -> bool
```

*Returns whether two rectangles are overlapping or touching*

### Music

#### `GetNoteName`

```python
GetNoteName(NoteNum: int) -> str
```

*Return the note name given a note number*

#### `VolTodB`

```python
VolTodB(Value: float) -> float
```

*Convert volume as a decimal (0.0 - 1.0) to a decibel value*

### Formatting

#### `Zeros`

```python
Zeros(value, nChars, c='0') -> None
```

*TODO*

#### `Zeros_Strict`

```python
Zeros_Strict(value, nChars, c='0') -> None
```

*TODO*

#### `KnobAccelToRes2`

```python
KnobAccelToRes2(Value) -> None
```

*TODO*

---

## Constants and Flags

### Overview

FL Studio's MIDI scripting API defines numerous constants for flags, modes, and configuration values.

### Time Units (transport.getSongPos modes)

```python
SONGLENGTH_MS = 0          # Milliseconds
SONGLENGTH_S = 1           # Seconds
SONGLENGTH_ABSTICKS = 2    # Absolute ticks
SONGLENGTH_BARS = 3        # Bar component of B:S:T
SONGLENGTH_STEPS = 4       # Step component of B:S:T
SONGLENGTH_TICKS = 5       # Tick component of B:S:T
```

### Loop Modes

```python
LOOPMODE_PATTERN = 0       # Pattern looping
LOOPMODE_SONG = 1          # Song looping
```

### Start/Stop Options

```python
SS_Stop = 0                # Stop
SS_StartStep = 1           # Start (step edit mode only)
SS_Start = 2               # Start
```

### MIDI Status Codes

```python
NOTEOFF = 0x8              # Note off status
NOTEON = 0x9               # Note on status
CONTROLCHANGE = 0xB        # CC status
PROGRAMCHANGE = 0xC        # PC status
```

### PME Flags

```python
PME_System = 0x1           # System processing
PME_User = 0x2             # User processing
```

### Undo Flags

```python
UFT_All = 0                # All undo flags
```

---

## MIDI Reference Tables

### MIDI CC Numbers

```
0   Bank Select
1   Modulation
7   Volume
10  Pan
11  Expression
64  Sustain Pedal
120 All Sound Off
121 Reset All Controllers
122 Local Control
123 All Notes Off
```

### Note Number Reference

```
C-1:  0
C0:  12 (lowest MIDI note)
C4:  60 (Middle C)
C5:  72
C8:  108
G9: 127 (highest MIDI note)
```

### Velocity Reference

```
0         Note Off
1-63      Soft (pianissimo)
64-95     Medium (mezzo-forte)
96-127    Loud (fortissimo)
```

### references/examples-patterns.md

# Examples, Patterns & Templates

**Table of Contents**

**Script Templates:**
- [Complete MIDI Controller Template (class-based)](#complete-midi-controller-template-class-based)

**MIDI Controller Patterns:**
- [MIDI Learn with Hardware Feedback](#midi-learn-with-hardware-feedback)
- [Hardware LED Feedback Display](#hardware-led-feedback-display)
- [Pattern-based Track Routing](#pattern-based-track-routing)
- [Two-Way Sync with Hardware](#two-way-sync-with-hardware)
- [Custom Sysex Handling](#custom-sysex-handling)

**Piano Roll & Step Sequencer Patterns:**
- [Scale Enforcer](#scale-enforcer)
- [Batch Note Quantization](#batch-note-quantization)
- [Grid Beat Filler (step sequencer)](#grid-beat-filler-step-sequencer)

**Advanced Patterns:**
- [Performance Monitoring](#performance-monitoring)
- [Pattern-Based Automation Engine](#pattern-based-automation-engine)

**Debugging and Testing:**
- [ScriptLogger Class](#scriptlogger-class)
- [Testing MIDI Input](#testing-midi-input)

---

## Script Templates

### Complete MIDI Controller Template (class-based)

A professional class-based MIDI controller script template. Wraps FL Studio's
global callback functions into a controller class for cleaner state management
and separation of concerns.

```python
# name=My Professional Controller
# description=Complete MIDI controller template

import device
import mixer
import transport
import channels
import ui
import general

class MIDIController:
    def __init__(self):
        self.initialized = False
        self.cc_map = {}

    def on_init(self):
        if not device.isAssigned():
            print("No MIDI device assigned!")
            return

        print(f"Initialized: {device.getName()}")
        self.initialized = True

        # Send welcome message
        device.midiOutMsg(0xB0, 0, 121, 0)

    def on_deinit(self):
        print("Script shutting down")

    def on_midi_cc(self, cc_num, value):
        """Handle CC messages"""

        # Volume CC (CC 7)
        if cc_num == 7:
            volume = value / 127.0
            mixer.setTrackVolume(mixer.trackNumber(), volume)
            return True

        # Pan CC (CC 10)
        if cc_num == 10:
            pan = (value / 127.0) * 2.0 - 1.0
            mixer.setTrackPan(mixer.trackNumber(), pan)
            return True

        return False

    def on_midi_note(self, note_num, velocity):
        """Handle note messages"""
        # Map pads to tracks
        track = note_num % 8
        mixer.setActiveTrack(track)
        return True

# Global controller instance
controller = MIDIController()

def OnInit():
    controller.on_init()

def OnDeInit():
    controller.on_deinit()

def OnControlChange(msg):
    controller.on_midi_cc(msg.data1, msg.data2)

def OnNoteOn(msg):
    controller.on_midi_note(msg.note, msg.velocity)
```

---

## MIDI Controller Patterns

### MIDI Learn with Hardware Feedback

Implements a MIDI learn mode where CC 122 toggles learn mode, stores mappings,
and sends confirmation back to the hardware controller.

```python
import device
import mixer

# Store learned CCs
cc_map = {}

def processMIDICC(eventData):
    # If CC 122 (local control) = learn mode
    if eventData.controllerNumber == 122:
        # Store CC to track mapping
        cc_map[eventData.controllerNumber] = 0

        # Send back confirmation to hardware
        device.midiOutMsg(0xB0, 0, 122, 127)
    else:
        # Use learned mapping
        if eventData.controllerNumber in cc_map:
            track = cc_map[eventData.controllerNumber]
            value = eventData.value / 127.0
            mixer.setTrackVolume(track, value)

def onInit():
    if device.isAssigned():
        print(f"Device: {device.getName()}")
```

### Hardware LED Feedback Display

Drives hardware LEDs and displays based on FL Studio transport and mixer state.
Sends note-on messages for LED control and CC messages for display values.

```python
import device
import transport
import mixer

def updateLEDs():
    # Turn on LED 1 if playing
    if transport.isPlaying():
        device.midiOutMsg(0x90, 0, 60, 127)
    else:
        device.midiOutMsg(0x90, 0, 60, 0)

    # Show current track on display
    track = mixer.trackNumber()
    device.midiOutMsg(0xB0, 0, 20, track)

def processMIDICC(eventData):
    if eventData.controllerNumber == 123:
        updateLEDs()

def onInit():
    updateLEDs()
```

### Pattern-based Track Routing

Routes patterns to specific mixer tracks using a dictionary mapping. Useful for
organizing multi-pattern projects with consistent mixer routing.

```python
import patterns
import mixer
import arrangement

# Route patterns to different mixer tracks
pattern_routing = {
    0: 1,   # Pattern 0 -> Track 1
    1: 2,   # Pattern 1 -> Track 2
    2: 3,   # Pattern 2 -> Track 3
}

def onInit():
    # Set up routing when script starts
    for pattern_idx, track_idx in pattern_routing.items():
        if patterns.isPatternValid(pattern_idx):
            # Logic to route pattern output
            pass
```

### Two-Way Sync with Hardware

Tracks hardware state to prevent feedback loops when syncing values between
FL Studio and a hardware controller. Only processes a CC if its value differs
from the last known hardware state.

```python
# Track hardware state to avoid feedback loops
hardware_state = {}

def OnControlChange(msg):
    cc = msg.data1
    value = msg.data2

    # Only act if different from last hardware value
    if hardware_state.get(cc) != value:
        hardware_state[cc] = value

        # Process CC
        if cc == 7:
            mixer.setTrackVolume(0, value / 127.0)

        # Send back to hardware for confirmation
        device.midiOutMsg(0xB0, 0, cc, value)
```

### Custom Sysex Handling

Parses incoming System Exclusive messages by checking the manufacturer ID bytes
and responds with an identity reply. Useful for device handshake and
configuration exchange.

```python
def OnSysEx(msg):
    # Parse sysex message
    data = bytes(msg.sysex_data)  # Full sysex message

    # Manufacturer ID check (first 3 bytes after F0)
    if data[1:4] == bytes([0x7E, 0x00, 0x09]):  # Universal inquiry
        # Send identity reply
        reply = bytes([0xF0, 0x7E, 0x00, 0x09, 0x02, 0x00, 0x00, 0x00, 0xF7])
        device.midiOutSysex(reply)
```

---

## Piano Roll & Step Sequencer Patterns

### Scale Enforcer

Snaps all notes in a piano roll selection to the nearest note within a given
scale. Modify `scale_intervals` for different scales (e.g., minor, pentatonic).

```python
import flpianoroll

# Define a scale (C major: C, D, E, F, G, A, B)
scale_intervals = [0, 2, 4, 5, 7, 9, 11]

score = flpianoroll.score

# Snap all notes to scale
for note in score.notes:
    octave = note.number // 12
    note_in_octave = note.number % 12

    # Find closest note in scale
    closest_interval = min(
        scale_intervals,
        key=lambda x: abs(x - note_in_octave)
    )

    note.number = octave * 12 + closest_interval
```

### Batch Note Quantization

Quantizes all note start times in a piano roll selection to the nearest grid
position. Adjust `grid_size` for different quantization resolutions (e.g.,
`480 // 8` for 32nd notes).

```python
import flpianoroll

# Quantize notes to 16th notes (assuming PPQ = 480)
grid_size = 480 // 4  # 16th note

score = flpianoroll.score

for note in score.notes:
    # Round to nearest grid
    quantized_time = round(note.time / grid_size) * grid_size
    note.time = quantized_time
```

### Grid Beat Filler (step sequencer)

Fills a channel's 16-step sequencer grid at regular intervals with an offset.
Useful for quickly programming drum patterns programmatically.

```python
import channels

def fill_channel(idx: int, interval: int, offset: int):
    """Fill a channel's step sequencer at regular intervals."""
    for i in range(16):
        if (i - offset) % interval == 0:
            channels.setGridBit(idx, i, True)

# Kick on every beat
fill_channel(0, 4, 0)
# Clap on beat 2 and 4
fill_channel(1, 8, 4)
# Hi-hat on every 8th note
fill_channel(2, 2, 0)
# Snare on beat 2 and 4
fill_channel(3, 8, 4)
```

---

## Advanced Patterns

### Performance Monitoring

A decorator-based performance monitor that measures callback execution time and
warns when any callback exceeds 10ms. Accumulates timing history for profiling.

```python
import time

class PerformanceMonitor:
    def __init__(self):
        self.callback_times = {}

    def measure(self, callback_name):
        def decorator(func):
            def wrapper(*args, **kwargs):
                start = time.time()
                result = func(*args, **kwargs)
                elapsed = time.time() - start

                if callback_name not in self.callback_times:
                    self.callback_times[callback_name] = []
                self.callback_times[callback_name].append(elapsed)

                # Warn if slow
                if elapsed > 0.01:  # 10ms
                    print(f"WARNING: {callback_name} took {elapsed*1000:.1f}ms")

                return result
            return wrapper
        return decorator

monitor = PerformanceMonitor()

@monitor.measure("OnControlChange")
def OnControlChange(msg):
    # Your code here
    pass
```

### Pattern-Based Automation Engine

Triggers MIDI CC messages at specific song positions within a pattern. Define
automation sequences as lists of `(position, cc_message)` tuples per pattern.

```python
import patterns
import transport
import device

class AutomationEngine:
    def __init__(self):
        self.pattern_automations = {}

    def set_automation(self, pattern_id, sequence):
        """Set automation sequence for a pattern"""
        self.pattern_automations[pattern_id] = sequence

    def on_timer(self):
        """Called periodically (implement with refresh thread)"""
        current_pattern = patterns.patternNumber()

        if current_pattern in self.pattern_automations:
            pos = transport.getSongPos()
            automation = self.pattern_automations[current_pattern]

            # Trigger automation at specific points
            for trigger_pos, cc_msg in automation:
                if abs(pos - trigger_pos) < 0.01:
                    device.midiOutMsg(*cc_msg)

automator = AutomationEngine()
automator.set_automation(0, [
    (0.0, (0xB0, 0, 7, 64)),   # CC 7 to 64 at beat 1
    (1.0, (0xB0, 0, 7, 100)),  # CC 7 to 100 at beat 2
])
```

---

## Debugging and Testing

### ScriptLogger Class

A reusable logger that prefixes messages with the device name. Includes
dedicated methods for MIDI message inspection and error logging with tracebacks.

```python
import device
import sys

class ScriptLogger:
    def __init__(self):
        self.log_file = None

    def log(self, message):
        """Log to console and file"""
        print(f"[{device.getName()}] {message}")
        # Could also write to file for debugging

    def log_midi(self, msg):
        """Log MIDI message details"""
        self.log(f"MIDI: Status=0x{msg.status:02X} Data1={msg.data1} Data2={msg.data2}")

    def log_error(self, error):
        """Log error with traceback"""
        self.log(f"ERROR: {str(error)}")
        import traceback
        traceback.print_exc()

logger = ScriptLogger()
```

### Testing MIDI Input

Uses the ScriptLogger to dump all incoming CC messages for debugging. Includes a
test trigger on CC 127 to verify that the script is loaded and responding.

```python
def OnControlChange(msg):
    # Log all CCs for debugging
    logger.log_midi(msg)

    # Test: Print CC map
    if msg.data1 == 127:  # Test CC
        print("Received test message - script is working!")
```

### references/piano-roll-edison.md

# Piano Roll & Edison Audio Scripting API

## Table of Contents

**Piano Roll API:**
- [flpianoroll.Note class (properties and methods)](#flpianorollnote)
- [flpianoroll.Marker class (properties and methods)](#flpianorollmarker)
- [flpianoroll.ScriptDialog class (methods)](#flpianorollscriptdialog)
- [flpianoroll.score object (properties and methods)](#flpianorollscore)

**Edison Audio API:**
- [enveditor.Utils module](#enveditorutils)

---

## Piano Roll Scripting API

### Overview

Piano roll scripts provide direct access to notes and markers in FL Studio's piano roll editor. They run within the context of the active piano roll when the user invokes them.

### Core Classes

### `flpianoroll.Note`

Represents a single note in the piano roll.

**Properties:**
- `number` (int) - MIDI note number (0-127), where 60 = Middle C
- `time` (int) - Note start time in ticks
- `length` (int) - Note duration in ticks
- `velocity` (float) - Note velocity (0.0-1.0)
- `pan` (float) - Panning (-1.0 to 1.0, 0.5 = center)
- `release` (float) - Note release (0.0-1.0)
- `color` (int) - Note color index (0-15)
- `fcut` (float) - Filter cutoff (0.0-1.0)
- `fres` (float) - Filter resonance (0.0-1.0)
- `pitchofs` (int) - Pitch offset in cents
- `repeats` (int) - Repeat mode (0-14)
- `slide` (bool) - Slide note flag
- `porta` (bool) - Portamento note flag
- `group` (int) - Group number for linking notes

**Methods:**
- `__init__()` - Create new note instance

### `flpianoroll.Marker`

Represents a marker in the piano roll.

**Properties:**
- `name` (str) - Marker name/label
- `time` (int) - Marker position in ticks
- `color` (int) - Marker color (0-15)

**Methods:**
- `__init__()` - Create new marker instance

### `flpianoroll.ScriptDialog`

Create and display dialog windows in piano roll scripts.

**Methods:**
- `__init__(title: str)` - Create dialog with title
- `add...()` - Various add methods for buttons, sliders, etc.
- `show()` - Display the dialog window

### `flpianoroll.score`

Access the current piano roll pattern.

**Properties:**
- `notes` - List of Note objects
- `markers` - List of Marker objects
- `length` - Pattern length in ticks

**Methods:**
- `addNote(note: Note) -> Note` - Add a note to the pattern
- `deleteNote(note: Note)` - Remove a note
- `clear()` - Clear all notes and markers
- `undo()` / `redo()` - Undo/redo operations

---

## Edison Audio Scripting API

### Overview

Edison scripts run within the Edison sample editor and can manipulate audio samples and access the audio editor's utilities.

### Key Modules

### `enveditor.Utils`

Utility functions for Edison sample editing.

**Available utilities:**
- Audio processing helpers
- Sample analysis functions
- Visualization utilities

### references/pyflp.md

# FLP File Parsing with PyFLP

## Table of Contents

- [Overview and Use Cases](#overview-and-use-cases)
- [pyflp.Project class](#pyflpproject)
- [pyflp.Channel class](#pyflpchannel)
- [pyflp.Pattern class](#pyflppattern)
- [Example: Load, Modify, Save](#pyflp-example)

## Overview and Use Cases

### Overview

PyFLP is a Python library for reading and writing FL Studio project files (.flp) programmatically, without needing FL Studio running.

### Use Cases

- Batch project processing
- Project analysis and statistics
- Automated project generation
- External project editing tools
- CI/CD pipeline integration

## PyFLP Structure

### `pyflp.Project`

Represents an entire FL Studio project file.

**Attributes:**
- `channels` - List of all channels in the project
- `patterns` - List of all patterns
- `arrangement` - Playlist arrangement
- `mixer` - Mixer track settings
- `tempo` - Project tempo (BPM)
- `version` - FL Studio version that saved the file

**Methods:**
- `load(filename)` - Load FLP file
- `save(filename)` - Save FLP file
- `open(filename)` - Context manager for file access

### `pyflp.Channel`

Represents a synthesizer or sampler channel.

**Attributes:**
- `name` - Channel name
- `color` - Channel color
- `active` - Whether channel is enabled
- `volume` - Channel volume (0-1)
- `pan` - Channel panning (-1 to 1)

**Methods:**
- `get_plugins()` - Get effects on channel

### `pyflp.Pattern`

Represents a pattern/clip in the project.

**Attributes:**
- `name` - Pattern name
- `length` - Pattern length in ticks
- `notes` - List of Note objects in pattern

**Methods:**
- `add_note()` - Add note to pattern
- `delete_note()` - Remove note from pattern

## PyFLP Example

```python
import pyflp

# Load a project
project = pyflp.Project.open('my_song.flp')

# Access channels
for channel in project.channels:
    print(f"{channel.name}: Volume={channel.volume}")

# Modify project
channel = project.channels[0]
channel.volume = 0.5
channel.name = "New Name"

# Save changes
project.save('my_song_modified.flp')
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "delorenj",
  "slug": "flstudio-scripting",
  "displayName": "FL Studio Scripting",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770394222915,
    "commit": "https://github.com/openclaw/skills/commit/94476e29cff163fa7a265706326d91fc526e68b3"
  },
  "history": []
}
```

