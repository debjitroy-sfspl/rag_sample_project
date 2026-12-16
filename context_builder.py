def build_context(documents):

    context = ""

    for index, document in enumerate(documents):

        context += f"\nContext {index + 1}:\n"

        context += document

    return context

if __name__ == "__main__":

    sample_documents = [
        "Applicants must provide identity proof and address proof.",

        "Salaried applicants must provide their latest three salary slips.",

        "Applicants may also be asked for a recent bank statement."
    ]

    context = build_context(sample_documents)

    print("\nGenerated Context:\n")
    print(context)