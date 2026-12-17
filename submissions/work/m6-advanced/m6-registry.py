
class Exporter:
    registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Exporter.registry[cls.fmt] = cls

    @classmethod
    def create(cls, fmt):
        return cls.registry[fmt]()

    def export(self, data):
        raise NotImplementedError


class CsvExporter(Exporter):
    fmt = "csv"

    def export(self, data):
        for row in data:
            print(",".join(map(str, row)))


class JsonExporter(Exporter):
    fmt = "json"

    def export(self, data):
        print(data)


data = [[1, "Asha"], [2, "Ravi"]]

csv = Exporter.create("csv")
json = Exporter.create("json")

print(list(Exporter.registry.keys()))
csv.export(data)
json.export(data)
