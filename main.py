from dotenv import load_dotenv
from importlib.metadata import version
load_dotenv()

from langchain_core import __version__ as core_version
from langchain_google_genai import ChatGoogleGenerativeAI



def main():
    lmm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature=0.5)
    response=lmm.invoke("Write a poem about AI in 4 lines")
    print(response)

if __name__=="__main__":
    main()