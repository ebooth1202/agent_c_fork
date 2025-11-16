import csv
import io
import json
from typing import Any, Iterable, List, Dict, Optional, Sequence, Union
from pydantic import BaseModel
from .base import StringSerializer

class CSVStringSerializer(StringSerializer):
    """
    CSV serializer/deserializer built on top of StringSerializer.

    Serialization rules
    -------------------
    - list[dict]: uses the union of keys across rows (preserving first-seen order).
      Missing keys are written as empty cells.
    - dict: treated as a single-row table; header is the dict's keys in given order.
    - list[list|tuple]: written as rows without a header.
    - BaseModel or list[BaseModel]: converted to dict(s) via model_dump(mode='json').
    - Scalars (str/int/float/bool/None): returned via the base quick-serialize unless
      force_encoding=True, in which case they're wrapped as a 1x1 CSV.

    Cell conversion
    ---------------
    - Scalars (str/int/float/bool/None): written as their string form.
    - Any non-scalar (dict/list/tuple/set/obj): JSON-encoded with separators=(',', ':')
      to avoid commas/spaces and ensure safe round-trips.

    Deserialization rules
    ---------------------
    - Uses csv.Sniffer to detect dialect and header.
    - If a header is detected: returns list[dict[str, str]] (all values are strings).
    - If no header: returns list[list[str]].
    """

    @classmethod
    def serialize(cls, data: Any, force_encoding: bool = False) -> Optional[str]:
        # Try the base quick path for trivial scalars & BaseModel passthrough
        quick = cls._try_quick_serialize(data, force_encoding=force_encoding)
        if quick is not None and not force_encoding:
            return quick

        # Normalize BaseModel / list[BaseModel] to dict(s)
        data = cls._coerce_models(data)

        # Handle dict → single row with header
        if isinstance(data, dict):
            fieldnames = list(data.keys())
            rows = [data]
            return cls._write_dict_rows(fieldnames, rows)

        # Handle list/tuple inputs
        if isinstance(data, (list, tuple)):
            if not data:  # empty sequence → empty string
                return ""

            # If list of dicts?
            if all(isinstance(r, dict) for r in data):
                fieldnames = cls._collect_fieldnames_preserving_order(data)  # type: ignore[arg-type]
                return cls._write_dict_rows(fieldnames, data)  # type: ignore[arg-type]

            # If list of BaseModel was missed (edge) — already coerced above, but safe-guard:
            if all(isinstance(r, BaseModel) for r in data):
                dict_rows = [r.model_dump(mode='json') for r in data]  # type: ignore[union-attr]
                fieldnames = cls._collect_fieldnames_preserving_order(dict_rows)
                return cls._write_dict_rows(fieldnames, dict_rows)

            # If list of sequences → raw rows, no header
            if all(isinstance(r, (list, tuple)) for r in data):
                return cls._write_matrix_rows(data)  # type: ignore[arg-type]

            # Mixed or unsupported content: coerce each element to a single-cell row
            return cls._write_matrix_rows([[cls._cell(value)] for value in data])

        # Any other object → attempt to JSON-encode as single-cell CSV if forced,
        # otherwise give the string representation (already handled by quick unless forced)
        if force_encoding:
            return cls._write_matrix_rows([[cls._cell(data)]])
        return str(data)

    @classmethod
    def deserialize(cls, input: str) -> Any:
        """
        Deserialize CSV into:
          - list[dict[str, str]] when a header row is detected
          - list[list[str]] otherwise
        All values are returned as strings (CSV has no native typing).
        """
        if input is None:
            return []

        text = input.strip("\ufeff")  # strip potential UTF-8 BOM
        if not text:
            return []

        # Sniff dialect & header presence
        try:
            sniffer = csv.Sniffer()
            # Use a sizable sample but avoid huge memory spikes
            sample = text[:10000]
            dialect = sniffer.sniff(sample)
            has_header = sniffer.has_header(sample)
        except Exception:
            # Fallback to RFC4180-ish defaults
            dialect = csv.excel
            has_header = False

        stream = io.StringIO(text, newline="")
        if has_header:
            reader = csv.DictReader(stream, dialect=dialect)
            # DictReader may yield None keys if malformed; guard by converting to str keys and replacing None
            out: List[Dict[str, str]] = []
            for row in reader:
                fixed = {("" if k is None else str(k)): ("" if v is None else v) for k, v in row.items()}
                out.append(fixed)
            return out
        else:
            reader = csv.reader(stream, dialect=dialect)
            return [[("" if v is None else v) for v in row] for row in reader]

    # --------------------
    # Helpers
    # --------------------

    @staticmethod
    def _coerce_models(data: Any) -> Any:
        """Convert BaseModel or list[BaseModel] to dicts via model_dump(mode='json')."""
        if isinstance(data, BaseModel):
            return data.model_dump(mode='json')
        if isinstance(data, (list, tuple)) and data and all(isinstance(x, BaseModel) for x in data):
            return [x.model_dump(mode='json') for x in data]
        return data

    @staticmethod
    def _collect_fieldnames_preserving_order(rows: Iterable[Dict[str, Any]]) -> List[str]:
        """
        Compute a field order by first-seen key order across all dict rows.
        This produces stable, human-intuitive headers.
        """
        seen: Dict[str, None] = {}
        for row in rows:
            for k in row.keys():
                if k not in seen:
                    seen[k] = None
        return list(seen.keys())

    @classmethod
    def _write_dict_rows(cls, fieldnames: Sequence[str], rows: Iterable[Dict[str, Any]]) -> str:
        buf = io.StringIO(newline="")
        writer = csv.DictWriter(buf, fieldnames=list(fieldnames), extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            # Convert all cells
            safe_row = {str(k): cls._cell(row.get(k)) for k in fieldnames}
            writer.writerow(safe_row)
        return buf.getvalue()

    @classmethod
    def _write_matrix_rows(cls, rows: Iterable[Sequence[Any]]) -> str:
        buf = io.StringIO(newline="")
        writer = csv.writer(buf)
        for row in rows:
            writer.writerow([cls._cell(v) for v in row])
        return buf.getvalue()

    @classmethod
    def _cell(cls, value: Any) -> str:
        """
        Convert a value into a CSV-safe string:
          - Scalars → str(value)
          - Non-scalars → json.dumps(value, separators=(',', ':'))
        """
        if value is None:
            return ""
        # Fast path for common scalars
        if isinstance(value, (str, int, float, bool)):
            return str(value)
        # If it's a BaseModel, dump to dict first
        if isinstance(value, BaseModel):
            value = value.model_dump(mode='json')
        # Fallback to JSON for complex/nested structures
        try:
            return json.dumps(value, separators=(",", ":"), ensure_ascii=False)
        except TypeError:
            # Last resort: string representation
            return str(value)
