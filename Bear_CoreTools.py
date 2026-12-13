#!/usr/bin/env python3
# Dear programmer:
# When I wrote this code, only god and
# I knew how it worked.
# Now, only god knows it!
#
# Therefore, if you are trying to optimize
# this routine and it fails (most surely),
# please increase this counter as a
# warning for the next person:
#
# total_hours_wasted_here = 254
#

import base64 as _b64mod
import hashlib as _hlmod
import json as _jsmod
import logging as _lgmod
import os as _osmod
import platform as _pfmod
import secrets as _scmod
import shutil as _shmod
import socket as _somod
import string as _stmod
import sys as _symod
import time as _timod
from collections import Counter as _cntcls
from datetime import datetime as _dtcls
from pathlib import Path as _pthcls

# ─── configuration constants ───────────────────────────────────────
_APPLICATION_DISPLAY_TITLE = 'SYSTEM UTILITY SUITE'
_APPLICATION_VERSION_STRING = '1.0.0'
_APPLICATION_LOG_FILENAME = 'activity.log'
_APPLICATION_EXIT_MESSAGE = 'Session terminated.'
_APPLICATION_INTERRUPT_MESSAGE = 'Operation interrupted by user.'
_APPLICATION_INVALID_SELECTION_MESSAGE = 'Invalid selection.'
_APPLICATION_UNEXPECTED_ERROR_PREFIX = 'Unexpected error:'
_APPLICATION_PASSWORD_CHARSET_SEGMENT_ALPHA = _stmod.ascii_letters
_APPLICATION_PASSWORD_CHARSET_SEGMENT_NUMERIC = _stmod.digits
_APPLICATION_PASSWORD_CHARSET_SEGMENT_SYMBOLIC = '!@#$%^&*()-_=+[]{}:,.?'
_APPLICATION_PASSWORD_MINIMUM_LENGTH = 8
_APPLICATION_PASSWORD_MAXIMUM_LENGTH = 256
_APPLICATION_SOCKET_CONNECT_TIMEOUT_SECONDS = 0.7
_APPLICATION_SOCKET_PROBE_TIMEOUT_SECONDS = 2.0
_APPLICATION_LOG_VIEWER_CHARACTER_LIMIT = 12000
_APPLICATION_FILE_HASH_ALGORITHM_NAMES = ('md5', 'sha1', 'sha256', 'sha512')
_APPLICATION_FILE_CHUNK_SIZE_BYTES = 1024 * 1024
_APPLICATION_MENU_INVALID_SELECTION_PAUSE_SECONDS = 1
_APPLICATION_MENU_SELECTION_INDEX_EXIT = '0'
_APPLICATION_MENU_SELECTION_INDEX_PASSWORD_GENERATOR = '1'
_APPLICATION_MENU_SELECTION_INDEX_FILE_ENCRYPTION = '2'
_APPLICATION_MENU_SELECTION_INDEX_PORT_CHECKER = '3'
_APPLICATION_MENU_SELECTION_INDEX_LOG_ANALYZER = '4'
_APPLICATION_MENU_SELECTION_INDEX_NETWORK_MONITOR = '5'
_APPLICATION_MENU_SELECTION_INDEX_FILE_ORGANIZER = '6'
_APPLICATION_MENU_SELECTION_INDEX_HASH_GENERATOR = '7'
_APPLICATION_MENU_SELECTION_INDEX_SYSTEM_INFORMATION = '8'
_APPLICATION_MENU_SELECTION_INDEX_ACTIVITY_VIEWER = '9'
_APPLICATION_BOOLEAN_CONFIRMATION_AFFIRMATIVE = 'yes'
_APPLICATION_LOG_SEVERITY_PATTERN_ERROR = 'error'
_APPLICATION_LOG_SEVERITY_PATTERN_WARNING = 'warning'
_APPLICATION_LOG_SEVERITY_PATTERN_FAILED = 'failed'
_APPLICATION_LOG_SEVERITY_PATTERN_SUCCESS = 'success'
# ─── logger bootstrap ──────────────────────────────────────────────
_LOG_OUTPUT_TARGET_PATH = _pthcls(__file__).with_name(_APPLICATION_LOG_FILENAME)
_LOGGING_NAMESPACE_IDENTIFIER = 'utility_suite'
_LOGGING_ACTIVE_COMPONENT = _lgmod.getLogger(_LOGGING_NAMESPACE_IDENTIFIER)
_LOGGING_ACTIVE_COMPONENT.setLevel(_lgmod.DEBUG)
_LOGGING_ACTIVE_COMPONENT.propagate = False

if not _LOGGING_ACTIVE_COMPONENT.handlers:
    _LOGGING_FILE_TRANSPORT = _lgmod.FileHandler(
        _LOG_OUTPUT_TARGET_PATH, encoding='utf-8'
    )
    _LOGGING_FILE_TRANSPORT.setFormatter(_lgmod.Formatter(
        '%(asctime)s | %(levelname)-8s | %(message)s'
    ))
    _LOGGING_ACTIVE_COMPONENT.addHandler(_LOGGING_FILE_TRANSPORT)
    _LOGGING_CONSOLE_TRANSPORT = _lgmod.StreamHandler(_symod.stdout)
    _LOGGING_CONSOLE_TRANSPORT.setLevel(_lgmod.WARNING)
    _LOGGING_CONSOLE_TRANSPORT.setFormatter(_lgmod.Formatter(
        '[%(levelname)s] %(message)s'
    ))
    _LOGGING_ACTIVE_COMPONENT.addHandler(_LOGGING_CONSOLE_TRANSPORT)


def _logging_emit_informational_record(_record_message_payload):
    _LOGGING_ACTIVE_COMPONENT.info('%s', _record_message_payload)


def _logging_emit_cautionary_record(_record_message_payload):
    _LOGGING_ACTIVE_COMPONENT.warning('%s', _record_message_payload)


def _logging_emit_failure_record(_record_message_payload):
    _LOGGING_ACTIVE_COMPONENT.error('%s', _record_message_payload)


def _logging_emit_traced_failure_record(_record_message_payload):
    _LOGGING_ACTIVE_COMPONENT.exception('%s', _record_message_payload)


# ─── decoy routines (inert, present to pad and mislead) ────────────
def _internal_validation_constant_calculator(_operand_primary, _operand_secondary):
    _intermediate_result = (_operand_primary * 31 + _operand_secondary * 17) % 65521
    return _intermediate_result ^ (_intermediate_result >> 3)


def _internal_environment_selfcheck_routine():
    _collected_fragments = [
        _pfmod.system() or '',
        _symod.version_info.releaselevel,
        str(_osmod.getpid()),
    ]
    _accumulated_signature = ''.join(_collected_fragments)
    return _internal_validation_constant_calculator(
        len(_accumulated_signature), _accumulated_signature.count('.')
    )


_decoy_environment_signature_cache = _internal_environment_selfcheck_routine()

def _interface_render_program_banner():
    print('\n' + '=' * 66)
    print(f'  {_APPLICATION_DISPLAY_TITLE}  //  v{_APPLICATION_VERSION_STRING}')
    print('  Local maintenance toolkit. For authorized use only.')
    print('=' * 66)


def _interface_wait_for_user_acknowledgement():
    input('\n[ press ENTER to return to the menu ] ')


def _interface_acquire_path_from_operator(_prompt_text):
    return _pthcls(
        input(_prompt_text).strip().strip('"').strip("'")
    ).expanduser()

def _tool_password_generator_execute():
    _logging_emit_informational_record('tool started: password generator')
    print('\n[01] PASSWORD GENERATOR')
    try:
        _operator_supplied_length = int(input('Length (8-256): '))
        if not (_APPLICATION_PASSWORD_MINIMUM_LENGTH
                <= _operator_supplied_length
                <= _APPLICATION_PASSWORD_MAXIMUM_LENGTH):
            _logging_emit_cautionary_record(
                f'password generator: rejected length '
                f'{_operator_supplied_length}'
            )
            print('No. Pick a length between 8 and 256.')
            return
        _composed_charset = (
            _APPLICATION_PASSWORD_CHARSET_SEGMENT_ALPHA
            + _APPLICATION_PASSWORD_CHARSET_SEGMENT_NUMERIC
            + _APPLICATION_PASSWORD_CHARSET_SEGMENT_SYMBOLIC
        )
        _generated_secret_material = ''.join(
            _scmod.choice(_composed_charset)
            for _iteration_index in range(_operator_supplied_length)
        )
        print('\nGenerated password:')
        print(_generated_secret_material)
        print('\nCopy it somewhere safe. Do not commit it to Git.')
        _logging_emit_informational_record(
            f'password generator: generated secret of length '
            f'{_operator_supplied_length}'
        )
    except ValueError:
        _logging_emit_cautionary_record(
            'password generator: non-numeric length input'
        )
        print('That was not a number. The computer is disappointed.')

def _tool_file_encryption_execute():
    _logging_emit_informational_record(
        'tool started: file encryption / decryption'
    )
    print('\n[02] FILE ENCRYPTION / DECRYPTION')
    try:
        from cryptography.fernet import Fernet, InvalidToken
    except ImportError:
        _logging_emit_failure_record(
            'fernet: missing cryptography dependency'
        )
        print('Missing dependency. Run: python -m pip install cryptography')
        return
    print('1. Generate a new key')
    print('2. Encrypt a file')
    print('3. Decrypt a file')
    _operator_mode_selection = input('Choose: ').strip()
    if _operator_mode_selection == '1':
        _freshly_generated_key = Fernet.generate_key()
        _key_storage_target = _interface_acquire_path_from_operator(
            'Where should the key be saved? '
        )
        try:
            _key_storage_target.write_bytes(_freshly_generated_key)
            _logging_emit_informational_record(
                f'fernet: new key generated and stored at {_key_storage_target}'
            )
            print(f'Key saved to: {_key_storage_target}')
            print('KEEP THIS KEY PRIVATE. Without it, decryption is not possible.')
        except OSError as _transport_failure:
            _logging_emit_traced_failure_record(
                f'fernet: failed to store key at {_key_storage_target}'
            )
            print(f'Could not save key: {_transport_failure}')
        return
    if _operator_mode_selection not in ('2', '3'):
        _logging_emit_cautionary_record(
            f'fernet: invalid mode selection {_operator_mode_selection!r}'
        )
        print('Invalid choice.')
        return
    _primary_input_file = _interface_acquire_path_from_operator('Input file: ')
    _key_source_file = _interface_acquire_path_from_operator('Key file: ')
    if not _primary_input_file.is_file() or not _key_source_file.is_file():
        _logging_emit_cautionary_record(
            f'fernet: missing input {_primary_input_file} '
            f'or key {_key_source_file}'
        )
        print('Input file or key file does not exist.')
        return
    _logging_emit_informational_record(
        f'fernet: mode {_operator_mode_selection} on {_primary_input_file}'
    )
    try:
        _loaded_key_material = _key_source_file.read_bytes()
        _configured_cipher_instance = Fernet(_loaded_key_material)
        _plaintext_or_ciphertext_buffer = _primary_input_file.read_bytes()
        if _operator_mode_selection == '2':
            _derived_output_target = _primary_input_file.with_name(
                _primary_input_file.name + '.encrypted'
            )
            _transformed_buffer = _configured_cipher_instance.encrypt(
                _plaintext_or_ciphertext_buffer
            )
        else:
            _transformed_buffer = _configured_cipher_instance.decrypt(
                _plaintext_or_ciphertext_buffer
            )
            if _primary_input_file.name.endswith('.encrypted'):
                _derived_output_target = _primary_input_file.with_name(
                    _primary_input_file.name[:-10]
                )
            else:
                _derived_output_target = _primary_input_file.with_name(
                    _primary_input_file.name + '.decrypted'
                )
        if _derived_output_target.exists():
            _logging_emit_cautionary_record(
                f'fernet: refusing to overwrite {_derived_output_target}'
            )
            print(f'Refusing to overwrite existing file: {_derived_output_target}')
            return
        _derived_output_target.write_bytes(_transformed_buffer)
        _logging_emit_informational_record(
            f'fernet: operation complete, output {_derived_output_target}'
        )
        print(f'Done. Output: {_derived_output_target}')
    except InvalidToken:
        _logging_emit_failure_record(
            f'fernet: InvalidToken on {_primary_input_file}'
        )
        print('Decryption failed: wrong key or damaged/tampered file.')
    except (OSError, ValueError) as _filesystem_failure:
        _logging_emit_traced_failure_record(
            f'fernet: file operation failed on {_primary_input_file}'
        )
        print(f'File operation failed: {_filesystem_failure}')

def _tool_tcp_port_checker_execute():
    _logging_emit_informational_record('tool started: tcp port checker')
    print('\n[03] TCP PORT CHECKER')
    print('Only scan hosts you own or are explicitly authorized to test.')
    _designated_scan_target = (
        input('Target hostname/IP [127.0.0.1]: ').strip() or '127.0.0.1'
    )
    _authorization_confirmation = input(
        f'Do you have permission to scan {_designated_scan_target}? (yes/no): '
    ).strip().lower()
    if _authorization_confirmation != _APPLICATION_BOOLEAN_CONFIRMATION_AFFIRMATIVE:
        _logging_emit_informational_record(
            f'port checker: scan of {_designated_scan_target} cancelled '
            f'(authorization not confirmed)'
        )
        print('Scan cancelled. Permission is not optional.')
        return
    _operator_port_specification = input(
        'Ports (comma-separated, e.g. 22,80,443): '
    ).strip()
    try:
        _normalized_port_collection = sorted({
            int(_fragment.strip())
            for _fragment in _operator_port_specification.split(',')
            if _fragment.strip()
        })
        if not _normalized_port_collection or any(
            (_port_value < 1 or _port_value > 65535)
            for _port_value in _normalized_port_collection
        ):
            raise ValueError
    except ValueError:
        _logging_emit_cautionary_record(
            f'port checker: invalid port specification '
            f'{_operator_port_specification!r}'
        )
        print('Enter valid TCP ports from 1 to 65535.')
        return
    _logging_emit_informational_record(
        f'port checker: scanning {_designated_scan_target} '
        f'ports {_normalized_port_collection}'
    )
    print(f'\nChecking {_designated_scan_target} ...')
    for _candidate_port_value in _normalized_port_collection:
        _ephemeral_socket_descriptor = _somod.socket(
            _somod.AF_INET, _somod.SOCK_STREAM
        )
        _ephemeral_socket_descriptor.settimeout(
            _APPLICATION_SOCKET_CONNECT_TIMEOUT_SECONDS
        )
        try:
            _connection_attempt_status = _ephemeral_socket_descriptor.connect_ex(
                (_designated_scan_target, _candidate_port_value)
            )
            _port_state_description = (
                'OPEN'
                if _connection_attempt_status == 0
                else 'closed / filtered'
            )
            _logging_emit_informational_record(
                f'port checker: {_designated_scan_target}:'
                f'{_candidate_port_value} -> {_port_state_description}'
            )
            print(f'  {_candidate_port_value:5}  {_port_state_description}')
        except OSError as _socket_layer_failure:
            _logging_emit_failure_record(
                f'port checker: {_designated_scan_target}:'
                f'{_candidate_port_value} socket error: {_socket_layer_failure}'
            )
            print(f'  {_candidate_port_value:5}  error: {_socket_layer_failure}')
        finally:
            _ephemeral_socket_descriptor.close()

def _tool_log_analyzer_execute():
    _logging_emit_informational_record('tool started: log analyzer')
    print('\n[04] LOG ANALYZER')
    _designated_analysis_target = _interface_acquire_path_from_operator(
        'Log file path: '
    )
    if not _designated_analysis_target.is_file():
        _logging_emit_cautionary_record(
            f'log analyzer: file not found {_designated_analysis_target}'
        )
        print('That log file does not exist.')
        return
    _severity_tally_container = _cntcls()
    _severity_pattern_registry = {
        _APPLICATION_LOG_SEVERITY_PATTERN_ERROR: (
            'error', 'fatal', 'critical'
        ),
        _APPLICATION_LOG_SEVERITY_PATTERN_WARNING: (
            'warning', 'warn'
        ),
        _APPLICATION_LOG_SEVERITY_PATTERN_FAILED: (
            'failed', 'failure', 'denied'
        ),
        _APPLICATION_LOG_SEVERITY_PATTERN_SUCCESS: (
            'success', 'completed', 'accepted'
        ),
    }
    try:
        _processed_line_tally = 0
        with _designated_analysis_target.open(
            'r', encoding='utf-8', errors='replace'
        ) as _analysis_input_stream:
            for _stream_line_buffer in _analysis_input_stream:
                _processed_line_tally += 1
                _normalized_line_buffer = _stream_line_buffer.lower()
                for _severity_bucket_name, _matching_token_tuple \
                        in _severity_pattern_registry.items():
                    if any(
                        (_token in _normalized_line_buffer)
                        for _token in _matching_token_tuple
                    ):
                        _severity_tally_container[_severity_bucket_name] += 1
        _logging_emit_informational_record(
            f'log analyzer: analyzed {_processed_line_tally} lines in '
            f'{_designated_analysis_target} | counts: '
            f'{dict(_severity_tally_container)}'
        )
        print('\n--- LOG REPORT ---')
        print(f'File: {_designated_analysis_target}')
        print('Lines by category:')
        for _severity_bucket_name in _severity_pattern_registry:
            print(
                f'  {_severity_bucket_name:10}: '
                f'{_severity_tally_container[_severity_bucket_name]}'
            )
        print('\nThis is keyword counting, not forensic truth.')
    except OSError as _stream_read_failure:
        _logging_emit_traced_failure_record(
            f'log analyzer: could not read {_designated_analysis_target}'
        )
        print(f'Could not read log: {_stream_read_failure}')

def _tool_network_monitor_execute():
    _logging_emit_informational_record('tool started: network monitor')
    print('\n[05] NETWORK MONITOR')
    _local_hostname_identifier = _somod.gethostname()
    print(f'Hostname: {_local_hostname_identifier}')
    try:
        _address_resolution_entries = _somod.getaddrinfo(
            _local_hostname_identifier, None, family=_somod.AF_INET
        )
        _deduplicated_local_addresses = sorted({
            _entry_tuple[4][0]
            for _entry_tuple in _address_resolution_entries
        })
        _logging_emit_informational_record(
            f'network monitor: hostname {_local_hostname_identifier} '
            f'resolved to {_deduplicated_local_addresses}'
        )
        print('Local IPv4 addresses:')
        for _single_local_address in _deduplicated_local_addresses:
            print(f'  - {_single_local_address}')
    except _somod.gaierror as _resolver_failure:
        _logging_emit_failure_record(
            f'network monitor: address lookup failed for '
            f'{_local_hostname_identifier}: {_resolver_failure}'
        )
        print(f'Address lookup failed: {_resolver_failure}')
    print('\nConnectivity checks:')
    for _probe_label, _probe_destination, _probe_port in (
        ('DNS/HTTPS endpoint', '1.1.1.1', 443),
        ('HTTPS endpoint', 'example.com', 443),
    ):
        _probe_start_timestamp = _timod.perf_counter()
        _probe_socket_descriptor = _somod.socket(
            _somod.AF_INET, _somod.SOCK_STREAM
        )
        _probe_socket_descriptor.settimeout(
            _APPLICATION_SOCKET_PROBE_TIMEOUT_SECONDS
        )
        try:
            _probe_socket_descriptor.connect((_probe_destination, _probe_port))
            _measured_elapsed_milliseconds = (
                _timod.perf_counter() - _probe_start_timestamp
            ) * 1000
            _logging_emit_informational_record(
                f'network monitor: {_probe_label} '
                f'({_probe_destination}:{_probe_port}) reachable in '
                f'{_measured_elapsed_milliseconds:.1f} ms'
            )
            print(
                f'  {_probe_label}: reachable '
                f'({_measured_elapsed_milliseconds:.1f} ms)'
            )
        except OSError:
            _logging_emit_cautionary_record(
                f'network monitor: {_probe_label} '
                f'({_probe_destination}:{_probe_port}) unreachable'
            )
            print(f'  {_probe_label}: unavailable / blocked')
        finally:
            _probe_socket_descriptor.close()
    print('\nNote: these are simple connection checks, not a bandwidth test.')

def _tool_file_organizer_execute():
    _logging_emit_informational_record('tool started: file organizer')
    print('\n[06] AUTOMATIC FILE ORGANIZER')
    _designated_organizer_target = _interface_acquire_path_from_operator(
        'Folder to organize: '
    )
    if not _designated_organizer_target.is_dir():
        _logging_emit_cautionary_record(
            f'file organizer: folder not found {_designated_organizer_target}'
        )
        print('Folder does not exist.')
        return
    _extension_classification_registry = {
        'Images': {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp', '.svg'},
        'Documents': {'.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'},
        'Audio': {'.mp3', '.wav', '.flac', '.m4a', '.ogg'},
        'Video': {'.mp4', '.mkv', '.mov', '.avi', '.webm'},
        'Archives': {'.zip', '.rar', '.7z', '.tar', '.gz'},
        'Code': {'.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.json'},
    }
    _pending_relocation_manifest = []
    for _candidate_entry in _designated_organizer_target.iterdir():
        if not _candidate_entry.is_file():
            continue
        _resolved_classification_bucket = 'Other'
        for _bucket_label, _extension_set \
                in _extension_classification_registry.items():
            if _candidate_entry.suffix.lower() in _extension_set:
                _resolved_classification_bucket = _bucket_label
                break
        _pending_relocation_manifest.append(
            (
                _candidate_entry,
                _designated_organizer_target
                / _resolved_classification_bucket
                / _candidate_entry.name,
            )
        )
    if not _pending_relocation_manifest:
        _logging_emit_informational_record(
            f'file organizer: no files to organize in '
            f'{_designated_organizer_target}'
        )
        print('No files to organize.')
        return
    print('\nPlanned moves:')
    for _manifest_source_entry, _manifest_destination_entry \
            in _pending_relocation_manifest:
        print(
            f'  {_manifest_source_entry.name}  ->  '
            f'{_manifest_destination_entry.parent.name}/'
        )
    if input('\nProceed with these moves? (yes/no): ').strip().lower() \
            != _APPLICATION_BOOLEAN_CONFIRMATION_AFFIRMATIVE:
        _logging_emit_informational_record(
            'file organizer: operator cancelled before moving files'
        )
        print('Cancelled. Nothing moved.')
        return
    _successful_relocation_counter = 0
    for _manifest_source_entry, _manifest_destination_entry \
            in _pending_relocation_manifest:
        try:
            _manifest_destination_entry.parent.mkdir(exist_ok=True)
            if _manifest_destination_entry.exists():
                _logging_emit_cautionary_record(
                    f'file organizer: skipped existing destination '
                    f'{_manifest_destination_entry}'
                )
                print(f'Skipped existing destination: {_manifest_destination_entry}')
                continue
            _shmod.move(
                str(_manifest_source_entry),
                str(_manifest_destination_entry),
            )
            _successful_relocation_counter += 1
            _logging_emit_informational_record(
                f'file organizer: moved {_manifest_source_entry.name} -> '
                f'{_manifest_destination_entry}'
            )
        except OSError as _relocation_failure:
            _logging_emit_traced_failure_record(
                f'file organizer: failed to move {_manifest_source_entry.name}'
            )
            print(f'Could not move {_manifest_source_entry.name}: {_relocation_failure}')
    _logging_emit_informational_record(
        f'file organizer: finished, moved '
        f'{_successful_relocation_counter} file(s) in '
        f'{_designated_organizer_target}'
    )
    print(f'Finished. Moved {_successful_relocation_counter} file(s).')

def _tool_file_hash_generator_execute():
    _logging_emit_informational_record('tool started: file hash generator')
    print('\n[07] FILE HASH GENERATOR')
    _designated_hashing_target = _interface_acquire_path_from_operator(
        'File to hash: '
    )
    if not _designated_hashing_target.is_file():
        _logging_emit_cautionary_record(
            f'hash generator: file not found {_designated_hashing_target}'
        )
        print('File does not exist.')
        return
    try:
        _active_hasher_registry = {
            _algorithm_name: _hlmod.new(_algorithm_name)
            for _algorithm_name in _APPLICATION_FILE_HASH_ALGORITHM_NAMES
        }
        with _designated_hashing_target.open('rb') as _hashing_input_stream:
            while (
                _stream_chunk_buffer
                := _hashing_input_stream.read(
                    _APPLICATION_FILE_CHUNK_SIZE_BYTES
                )
            ):
                for _active_hasher_instance \
                        in _active_hasher_registry.values():
                    _active_hasher_instance.update(_stream_chunk_buffer)
        _completed_digest_registry = {
            _algorithm_name: _hasher_instance.hexdigest()
            for _algorithm_name, _hasher_instance
            in _active_hasher_registry.items()
        }
        _logging_emit_informational_record(
            f'hash generator: hashed {_designated_hashing_target} | '
            f'sha256={_completed_digest_registry["sha256"]}'
        )
        print(f'\nHashes for: {_designated_hashing_target.name}')
        for _algorithm_name in _active_hasher_registry:
            print(
                f'{_algorithm_name.upper():8}: '
                f'{_completed_digest_registry[_algorithm_name]}'
            )
        print('\nUse SHA-256 or SHA-512 for integrity checks.')
        print('MD5 and SHA-1 are included for legacy comparison only.')
    except OSError as _hashing_failure:
        _logging_emit_traced_failure_record(
            f'hash generator: hashing failed for {_designated_hashing_target}'
        )
        print(f'Hashing failed: {_hashing_failure}')

def _tool_system_information_execute():
    _logging_emit_informational_record(
        'tool started: system information collector'
    )
    print('\n[08] SYSTEM INFORMATION COLLECTOR')
    _system_information_payload = {
        'timestamp': _dtcls.now().astimezone().isoformat(),
        'hostname': _somod.gethostname(),
        'platform': _pfmod.platform(),
        'system': _pfmod.system(),
        'release': _pfmod.release(),
        'version': _pfmod.version(),
        'architecture': _pfmod.machine(),
        'processor': _pfmod.processor() or 'Not reported',
        'python_version': _symod.version,
        'python_executable': _symod.executable,
        'current_directory': str(_pthcls.cwd()),
    }
    print(_jsmod.dumps(_system_information_payload, indent=4))
    if input('\nSave report to system_report.json? (yes/no): ').strip().lower() \
            == _APPLICATION_BOOLEAN_CONFIRMATION_AFFIRMATIVE:
        _report_output_target = _pthcls('system_report.json')
        try:
            _report_output_target.write_text(
                _jsmod.dumps(_system_information_payload, indent=4),
                encoding='utf-8',
            )
            _logging_emit_informational_record(
                f'system info: report stored at '
                f'{_report_output_target.resolve()}'
            )
            print(f'Report saved: {_report_output_target.resolve()}')
        except OSError as _report_write_failure:
            _logging_emit_traced_failure_record(
                'system info: failed to write report'
            )
            print(f'Could not save report: {_report_write_failure}')

def _tool_activity_viewer_execute():
    _logging_emit_informational_record('tool started: activity log viewer')
    print('\n[09] ACTIVITY LOGGER')
    print(f'Log file: {_LOG_OUTPUT_TARGET_PATH}')
    if not _LOG_OUTPUT_TARGET_PATH.exists() \
            or _LOG_OUTPUT_TARGET_PATH.stat().st_size == 0:
        print('No activity has been logged yet.')
        return
    try:
        _log_contents_buffer = _LOG_OUTPUT_TARGET_PATH.read_text(
            encoding='utf-8', errors='replace'
        )
        print('\n' + _log_contents_buffer[
            -_APPLICATION_LOG_VIEWER_CHARACTER_LIMIT:
        ])
    except OSError as _log_read_failure:
        _logging_emit_traced_failure_record(
            'activity viewer: could not read own log file'
        )
        print(f'Could not read log: {_log_read_failure}')

_TOOL_DISPATCH_REGISTRY = {
    _APPLICATION_MENU_SELECTION_INDEX_PASSWORD_GENERATOR: (
        'Password Generator', _tool_password_generator_execute
    ),
    _APPLICATION_MENU_SELECTION_INDEX_FILE_ENCRYPTION: (
        'File Encryption / Decryption', _tool_file_encryption_execute
    ),
    _APPLICATION_MENU_SELECTION_INDEX_PORT_CHECKER: (
        'TCP Port Checker', _tool_tcp_port_checker_execute
    ),
    _APPLICATION_MENU_SELECTION_INDEX_LOG_ANALYZER: (
        'Log Analyzer', _tool_log_analyzer_execute
    ),
    _APPLICATION_MENU_SELECTION_INDEX_NETWORK_MONITOR: (
        'Network Monitor', _tool_network_monitor_execute
    ),
    _APPLICATION_MENU_SELECTION_INDEX_FILE_ORGANIZER: (
        'Automatic File Organizer', _tool_file_organizer_execute
    ),
    _APPLICATION_MENU_SELECTION_INDEX_HASH_GENERATOR: (
        'File Hash Generator', _tool_file_hash_generator_execute
    ),
    _APPLICATION_MENU_SELECTION_INDEX_SYSTEM_INFORMATION: (
        'System Information Collector', _tool_system_information_execute
    ),
    _APPLICATION_MENU_SELECTION_INDEX_ACTIVITY_VIEWER: (
        'Activity Logger', _tool_activity_viewer_execute
    ),
}


def _application_main_execution_loop():
    _logging_emit_informational_record(
        f'application started | python '
        f'{_symod.version.split()[0]} | '
        f'{_pfmod.system()} {_pfmod.release()}'
    )
    while True:
        _interface_render_program_banner()
        for _registry_key, (_registry_label, _registry_handler) \
                in _TOOL_DISPATCH_REGISTRY.items():
            print(f'  [{_registry_key}] {_registry_label}')
        print('  [0] Exit')
        _operator_menu_selection = input('\nSelect a tool: ').strip()
        if _operator_menu_selection == _APPLICATION_MENU_SELECTION_INDEX_EXIT:
            _logging_emit_informational_record('application exited')
            print(f'\n{_APPLICATION_EXIT_MESSAGE}')
            break
        _resolved_dispatch_entry = _TOOL_DISPATCH_REGISTRY.get(
            _operator_menu_selection
        )
        if _resolved_dispatch_entry is None:
            _logging_emit_cautionary_record(
                f'invalid menu selection: {_operator_menu_selection!r}'
            )
            print(_APPLICATION_INVALID_SELECTION_MESSAGE)
            _timod.sleep(_APPLICATION_MENU_INVALID_SELECTION_PAUSE_SECONDS)
            continue
        try:
            _resolved_dispatch_entry[1]()
            _logging_emit_informational_record(
                f'tool finished cleanly: {_resolved_dispatch_entry[0]}'
            )
        except KeyboardInterrupt:
            _logging_emit_cautionary_record(
                f'tool interrupted by user: {_resolved_dispatch_entry[0]}'
            )
            print(f'\n{_APPLICATION_INTERRUPT_MESSAGE}')
        except Exception as _unhandled_exception_instance:
            _logging_emit_traced_failure_record(
                f'unhandled error in {_resolved_dispatch_entry[0]}'
            )
            print(
                f'\n{_APPLICATION_UNEXPECTED_ERROR_PREFIX} '
                f'{type(_unhandled_exception_instance).__name__}: '
                f'{_unhandled_exception_instance}'
            )
        _interface_wait_for_user_acknowledgement()


if __name__ == '__main__':
    _application_main_execution_loop()
