"""CPU contract shared by every ISA of the emulator framework.

A CPU object exposes:
  reset()                 power-on / reset state
  step() -> int           execute one instruction (or take one interrupt), return the cycles used
  cycles                  total cycles executed since reset (the unit is the machine cycle of the ISA)
  pc                      address of the next instruction
  regs() -> dict          named registers, for dumps and traces
  breakpoints             set of addresses; run() stops before executing one
  trace_hook              None or fn(record): called after every instruction with a TraceRecord
  run(max_cycles, until)  step until max_cycles, a breakpoint, a halt or until(cpu) is true;
                          returns 'cycles' | 'break' | 'halt' | 'until'

Results of an emulator built on this contract are INFERRED until they reproduce a reference
trace (docs/systems/emulators.md, section 2).
"""
from collections import namedtuple

# pc: address of the instruction; op: first byte; operand: following bytes (tuple);
# ea: effective address read or written (or None); mv: value read, written or output (or None);
# call_target: for a subroutine-call opcode of the SCRT convention, the inline address (or None).
TraceRecord = namedtuple('TraceRecord', 'pc op operand ea mv cycles')


class CPUBase:
    breakpoints = None
    trace_hook = None
    cycles = 0

    def reset(self):
        raise NotImplementedError

    def step(self):
        raise NotImplementedError

    @property
    def pc(self):
        raise NotImplementedError

    def regs(self):
        raise NotImplementedError

    def run(self, max_cycles=10**9, until=None):
        end = self.cycles + max_cycles
        bps = self.breakpoints or ()
        while self.cycles < end:
            if self.pc in bps:
                return 'break'
            if until is not None and until(self):
                return 'until'
            if self.step() is None:
                return 'halt'
        return 'cycles'
