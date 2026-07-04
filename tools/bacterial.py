def identify_bacteria(data):

    bacteria = {

        "Escherichia coli": {
            "gram": "Negative",
            "shape": "Rod",
            "arrangement": "Single",
            "indole": "Positive",
            "mr": "Positive",
            "vp": "Negative",
            "citrate": "Negative",
            "motility": "Positive",
            "catalase": "Positive"
        },

        "Staphylococcus aureus": {
            "gram": "Positive",
            "shape": "Cocci",
            "arrangement": "Cluster",
            "indole": "Negative",
            "mr": "Positive",
            "vp": "Positive",
            "citrate": "Positive",
            "motility": "Negative",
            "catalase": "Positive"
        },

        "Streptococcus pyogenes": {
            "gram": "Positive",
            "shape": "Cocci",
            "arrangement": "Chain",
            "indole": "Negative",
            "mr": "Negative",
            "vp": "Negative",
            "citrate": "Negative",
            "motility": "Negative",
            "catalase": "Negative"
        }

    }

    results = []

    total_tests = len(data)

    for organism, tests in bacteria.items():

        score = 0

        for key in tests:

            if data[key] == tests[key]:
                score += 1

        percentage = round((score / total_tests) * 100)

        results.append({
            "name": organism,
            "score": score,
            "percentage": percentage
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results