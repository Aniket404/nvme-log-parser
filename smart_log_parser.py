#!/usr/bin/env python3
from dataclasses import dataclass

def le16(buf, off): return int.from_bytes(buf[off:off+2], "little")
def le32(buf, off): return int.from_bytes(buf[off:off+4], "little")
def le128(buf, off): return int.from_bytes(buf[off:off+16], "little")

def kelvin_to_celsius(k): return k - 273 if k is not None else None
def data_units_to_bytes(units): return units * 1000 * 512
def bytes_to_gib(n): return n / (1024**3)

@dataclass
class SmartHealth:
    critical_warning: int
    temperature_k: int
    temperature_c: int
    available_spare: int
    available_spare_threshold: int
    percentage_used: int
    data_units_read: int
    data_units_written: int
    host_read_commands: int
    host_write_commands: int
    controller_busy_time_minutes: int
    power_cycles: int
    power_on_hours: int
    unsafe_shutdowns: int
    media_errors: int
    num_err_log_entries: int
    warning_temp_time_minutes: int
    critical_temp_time_minutes: int
    temp_sensor_1_k: int | None
    temp_sensor_1_c: int | None

def parse_smart_log(buf: bytes) -> SmartHealth:
    if len(buf) != 512:
        raise ValueError(f"SMART log must be exactly 512 bytes, got {len(buf)} bytes")

    return SmartHealth(
        critical_warning=buf[0],
        temperature_k=le16(buf, 1),
        temperature_c=kelvin_to_celsius(le16(buf, 1)),
        available_spare=buf[3],
        available_spare_threshold=buf[4],
        percentage_used=buf[5],
        data_units_read=le128(buf, 32),
        data_units_written=le128(buf, 48),
        host_read_commands=le128(buf, 64),
        host_write_commands=le128(buf, 80),
        controller_busy_time_minutes=le128(buf, 96),
        power_cycles=le128(buf, 112),
        power_on_hours=le128(buf, 128),
        unsafe_shutdowns=le128(buf, 144),
        media_errors=le128(buf, 160),
        num_err_log_entries=le128(buf, 176),
        warning_temp_time_minutes=le32(buf, 192),
        critical_temp_time_minutes=le32(buf, 196),
        temp_sensor_1_k=le16(buf, 200),
        temp_sensor_1_c=kelvin_to_celsius(le16(buf, 200)),
    )

def to_human(s: SmartHealth) -> str:
    return f"""
SMART / Health Information (decoded)
-----------------------------------
Critical Warning                : 0x{s.critical_warning:02x}
Composite Temperature           : {s.temperature_k} K ({s.temperature_c} °C)
Available Spare                 : {s.available_spare}%
Available Spare Threshold       : {s.available_spare_threshold}%
Percentage Used                 : {s.percentage_used}%
Power Cycles                    : {s.power_cycles}
Power On Hours                  : {s.power_on_hours}
Unsafe Shutdowns                : {s.unsafe_shutdowns}
Media/Data Integrity Errors     : {s.media_errors}
Error Log Entries               : {s.num_err_log_entries}
"""
