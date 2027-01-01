
from pathlib import Path
from rdflib import Graph, Namespace, RDF

ONTOLOGY_FILE = Path(__file__).parent / "student_support.ttl"
SC = Namespace("http://studentcare.ai/ontology#")


class OntologyManager:

    def __init__(self):
        self.graph = Graph()
        self.graph.parse(ONTOLOGY_FILE, format="turtle")

    def get_guidance_documents(self, concern_name):

        concern = SC[concern_name]

        query = """
        PREFIX : <http://studentcare.ai/ontology#>

        SELECT ?source
        WHERE {
            ?concern :hasGuidanceDocument ?document .
            ?document :source ?source .
        }
        """

        results = self.graph.query(
            query,
            initBindings={"concern": concern}
        )

        return [str(row.source) for row in results]

    def show_ontology_summary(self):

        print("Ontology loaded successfully!")
        print("Total triples:", len(self.graph))

        concerns = [
            SC.AcademicDifficulty,
            SC.ExamStress,
            SC.TimeManagement,
            SC.UniversityAdjustment,
            SC.FinancialDifficulty,
            SC.SupportServiceUncertainty
        ]

        print("Student concern instances:", len(concerns))


if __name__ == "__main__":

    ontology = OntologyManager()

    ontology.show_ontology_summary()

    print("\nExam stress documents:")
    print(ontology.get_guidance_documents("ExamStress"))

    print("\nFinancial concern documents:")
    print(ontology.get_guidance_documents("FinancialDifficulty"))
