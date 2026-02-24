import wikipedia

def search_wikipedia(query):
    try:
        wikipedia.set_lang("en")

        # search results first
        results = wikipedia.search(query)

        if not results:
            return None

        # try getting summary of first result
        try:
            return wikipedia.summary(results[0], sentences=2)

        except wikipedia.exceptions.DisambiguationError as e:
            # pick the first valid option
            return wikipedia.summary(e.options[0], sentences=2)

        except wikipedia.exceptions.PageError:
            return None

    except Exception as e:
        print("Wikipedia Error:", e)
        return None