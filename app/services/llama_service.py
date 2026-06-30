import json
import requests

from .profile_service import analyze_profile
from .search_planner import build_search_queries
from .search_optimizer import optimize_queries
from .search_service import search_multiple_queries
from .knowledge_builder import build_knowledge_base
from .prompt_builder import build_prompt
from .response_parser import parse_llm_response

OLLAMA_URL = "http://localhost:11434/api/generate"


def get_recommendation(student_data):

    print("\n==========================================")
    print("      GLOBALPATHWAYS AI ENGINE")
    print("==========================================\n")

    # -------------------------------------------------
    # STEP 1
    # -------------------------------------------------

    print("STEP 1 : Profile Analysis")

    profile = analyze_profile(student_data)

    print("✓ Profile Generated\n")

    # -------------------------------------------------
    # STEP 2
    # -------------------------------------------------

    print("STEP 2 : Search Planning")

    queries = build_search_queries(profile)

    queries = optimize_queries(profile, queries)

    print(f"\nOptimized Queries : {len(queries)}\n")

    for q in queries:
        print("-", q)

    print()

    # -------------------------------------------------
    # STEP 3
    # -------------------------------------------------

    print("STEP 3 : Live Web Search")

    search_results = search_multiple_queries(queries)

    print(f"\nCollected {len(search_results)} search results.\n")

    # -------------------------------------------------
    # STEP 4
    # -------------------------------------------------

    print("STEP 4 : Knowledge Builder")

    knowledge = build_knowledge_base(search_results)

    print()

    for section, values in knowledge.items():

        if section == "sources":
            continue

        print(f"{section:<25}{len(values)}")

    print()

    # -------------------------------------------------
    # STEP 5
    # -------------------------------------------------

    print("STEP 5 : Prompt Builder")

    prompt = build_prompt(

        student_data=student_data,

        profile=profile,

        knowledge=knowledge

    )

    print("✓ Prompt Ready\n")

    # -------------------------------------------------
    # STEP 6
    # -------------------------------------------------

    print("STEP 6 : Sending to Ollama\n")

    try:

        response = requests.post(

            OLLAMA_URL,

            json={

                "model": "llama3.1:8b",

                "prompt": prompt,

                "stream": False

            },

            timeout=300

        )

        response.raise_for_status()

        result = response.json()

        ai_response = result.get("response", "")

        print("✓ LLM Response Received\n")        # -------------------------------------------------
        # STEP 7
        # -------------------------------------------------

        print("STEP 7 : Parsing Response")

        cleaned = ai_response.strip()

        # Remove markdown if LLM returns ```json
        if cleaned.startswith("```json"):
            cleaned = cleaned.replace("```json", "")
            cleaned = cleaned.replace("```", "")
            cleaned = cleaned.strip()

        elif cleaned.startswith("```"):
            cleaned = cleaned.replace("```", "")
            cleaned = cleaned.strip()

        try:

            parsed = json.loads(cleaned)

            print("✓ JSON Parsed Successfully")

        except Exception as parse_error:

            print("\n⚠ JSON Parsing Failed")
            print(parse_error)

            return {
                "success": False,
                "error": "LLM returned invalid JSON.",
                "raw_response": ai_response
            }

        # -------------------------------------------------
        # STEP 8
        # -------------------------------------------------

        print("STEP 8 : Attaching Sources")

        parsed["sources"] = knowledge.get("sources", [])

        # -------------------------------------------------
        # STEP 9
        # -------------------------------------------------

        print("STEP 9 : Normalizing Response")

        parsed = parse_llm_response(parsed)

        print("✓ Response Normalized")

        # -------------------------------------------------
        # STEP 10
        # -------------------------------------------------

        print("\n========== FINAL AI RESPONSE ==========\n")

        print(json.dumps(parsed, indent=4))

        print("\n=======================================\n")

        print("✓ Pipeline Completed Successfully\n")

        return parsed

    except requests.exceptions.Timeout:

        return {
            "success": False,
            "error": "Ollama request timed out."
        }

    except requests.exceptions.ConnectionError:

        return {
            "success": False,
            "error": "Unable to connect to Ollama. Make sure Ollama is running."
        }

    except Exception as e:

        print("\nUnexpected Error")
        print(e)

        return {
            "success": False,
            "error": str(e)
        }