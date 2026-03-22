# from transformers import pipeline

# # load local model (lightweight)
# generator = pipeline(
#     "text-generation",
#     model="distilgpt2",
#     max_length=512
# )

# def generate_answer(query, docs):
#     context = "\n\n".join(docs)

#     prompt = f"""
#     Answer the question based only on the context below.

#     Context:
#     {context}

#     Question:
#     {query}

#     Answer:
#     """

#     result = generator(prompt, max_new_tokens=150, do_sample=True)

#     return result[0]["generated_text"]

# from transformers import pipeline


# generator = pipeline(
#     "text2text-generation",
#     model="google/flan-t5-base"
# )

# def generate_answer(query, docs):
#     context = "\n\n".join(docs)

#     prompt = f"""
#     Answer the question based only on the context.

#     Context:
#     {context}

#     Question:
#     {query}

#     Answer:
#     """

#     result = generator(prompt, max_new_tokens=100)

#     return result[0]["generated_text"]

# from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
# model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

# def generate_answer(question, docs):
#     context = "\n".join(docs)

#     prompt = f"""
# Answer the question using ONLY the context below.
# If not found, say "Not found".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#     inputs = tokenizer(prompt, return_tensors="pt", truncation=True)
#     outputs = model.generate(**inputs, max_new_tokens=150)

#     return tokenizer.decode(outputs[0], skip_special_tokens=True)



# #api version 
# from openai import OpenAI
# client = OpenAI(api_key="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")

# response = client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {"role": "system", "content": "Answer using only provided context"},
#         {"role": "user", "content": prompt}
#     ]
# )

# return response.choices[0].message.content


#with extra power
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from openai import OpenAI

# ===== LOCAL MODEL =====
tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

# ===== API CLIENT =====
client = OpenAI(api_key="")  # optional


def generate_answer(question, docs, mode="local"):
    context = "\n\n".join(set(docs))[:2000]

    prompt = f"""
You are a legal assistant.

Answer ONLY using the context below.
If the answer is not found, say "Not found".

Context:
{context}

Question:
{question}

Answer:
"""

    # ===== LOCAL MODE =====
    if mode == "local":
        inputs = tokenizer(prompt, return_tensors="pt", truncation=True)

        outputs = model.generate(
            **inputs,
            max_new_tokens=100,
            temperature=0.2,
            do_sample=False
        )

        # return tokenizer.decode(outputs[0], skip_special_tokens=True)
        result = tokenizer.decode(outputs[0], skip_special_tokens=True)

# Remove prompt echo if present
        if "Answer:" in result:
            result = result.split("Answer:")[-1].strip()

        return result

    # ===== API MODE =====
    elif mode == "api":
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Answer using only provided context"},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content

    return "Invalid mode"


# only api model ...commented out the localmodel

# from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
# from openai import OpenAI

# ===== LOCAL MODEL (DISABLED) =====
# tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
# model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

# ===== API CLIENT =====
# client = OpenAI(api_key="s")


# def generate_answer(question, docs, mode="api"):  # default = api
#     context = "\n\n".join(set(docs))[:2000]

#     prompt = f"""
# You are a legal assistant.

# Answer ONLY using the context below.
# If the answer is not found, say "Not found".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#     # ===== ONLY API MODE =====
#     if mode == "api":
#         print("⚡ Using API model")

#         response = client.chat.completions.create(
#             model="gpt-4o-mini",
#             messages=[
#                 {"role": "system", "content": "Answer using only provided context"},
#                 {"role": "user", "content": prompt}
#             ]
#         )

#         return response.choices[0].message.content

#     return "API mode only (local disabled)"