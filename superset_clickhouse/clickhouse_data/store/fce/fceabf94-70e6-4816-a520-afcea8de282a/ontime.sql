ATTACH TABLE _ UUID 'b171e979-1de0-4ec1-9b7f-46a679a0f81c'
(
    `Year` UInt16,
    `Quarter` UInt8,
    `Month` UInt8,
    `DayofMonth` UInt8,
    `DayOfWeek` UInt8,
    `FlightDate` Date,
    `AirlineID` UInt32,
    `OriginAirportID` UInt32,
    `DestAirportID` UInt32,
    `Distance` UInt32
)
ENGINE = MergeTree
ORDER BY (Year, FlightDate)
SETTINGS index_granularity = 8192
