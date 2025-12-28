from abc import ABC, abstractmethod

class Report(ABC):
    @abstractmethod
    def generate(self, expenses):
        pass

class CategoryReport(Report):
    def generate(self, expenses):
        summary = {}
        for e in expenses:
            summary[e["category"]] = summary.get(e["category"], 0) + e["amount"]
        return summary
