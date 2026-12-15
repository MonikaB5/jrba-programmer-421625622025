# VPS Class Diagram

```mermaid
classDiagram
    class Parcel {
        - parcel_id
        - sender
        - destination
        - weight_kg
        - status
        + billable_weight
        + calculate_charge()
        + set_status(status)
        + to_dict()
    }
    class StandardParcel {
        + calculate_charge()
    }
    class ExpressParcel {
        + calculate_charge()
    }
    class FragileParcel {
        + calculate_charge()
    }
    class Hub {
        - _parcels
        + add_parcel(parcel)
        + get_parcel(parcel_id)
        + remove_parcel(parcel_id)
        + total_charge()
        + count_by_service()
    }
    class InvalidStatusError

    Parcel <|-- StandardParcel
    Parcel <|-- ExpressParcel
    StandardParcel <|-- FragileParcel
    Hub o-- Parcel
    Parcel ..> InvalidStatusError
```

Open `docs/class_diagram.drawio` in draw.io to edit or export the diagram as PNG for the report.
