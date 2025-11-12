import os # to read files from folders
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import FakeEmbeddings
from langchain_community.llms.fake import FakeListLLM
#export KMP_DUPLICATE_LIB_OK=TRUE

def load_file(file_path):
    loader = TextLoader(file_path)
    documents = loader.load()
    text_splitter = CharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
    docs = text_splitter.split_documents(documents)
    return docs

def vectorstore(docs):
    embeddings = FakeEmbeddings(size=128)
    store = FAISS.from_documents(docs, embeddings)
    store.save_local("faiss_index")
    return store

def qa(query):
    embeddings = FakeEmbeddings(size=128)
    store = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
    docs = store.similarity_search(query, k=3)

    # If no relevant docs found, return "I don't know"
    if not docs:
        return "I don't know"

    context = " ".join(" ".join([d.page_content for d in docs]).split())

    # If query words not in context, return "I don't know"
    query_words = set(query.lower().split())
    context_words = set(context.lower().split())
    common_ratio = len(query_words & context_words) / len(query_words)
     
    if len(query_words & context_words) == 0:   
        return "I don't know"

    # Use FakeListLLM to generate answer
    llm = FakeListLLM(responses=[context[:300]])
    prompt = f"""
Use the context below to answer the question.
<context>{context}</context>
Question: {query}"""
    return llm.generate([{"role": "user", "content": prompt}]).generations[0][0].text

# List all txt files in the data folder
data_folder = "data"
txt_files = [f for f in os.listdir(data_folder) if f.endswith(".txt")]

if not txt_files:
    print("No text files found in data folder.")
    exit()

# Let user choose file
print("Available text files:")
for i, f in enumerate(txt_files, 1):
    print(f"{i}. {f}")

choice = input("\nChoose a file by number: ")
try:
    file_index = int(choice) - 1
    if file_index not in range(len(txt_files)):
        print("Invalid choice. Exiting.")
        exit()
except:
    print("Invalid input. Exiting.")
    exit()

selected_file = os.path.join(data_folder, txt_files[file_index])
print(f"\nLoading '{txt_files[file_index]}' ...")
docs = load_file(selected_file)
vectorstore(docs)
print("Knowledge base created!")

# Ask questions loop
while True:
    q = input("\nQuestion (type 'exit' to quit): ")
    if q.lower() == "exit":
        print("Goodbye!")
        break
    answer = qa(q)
    print("Answer:", answer)

