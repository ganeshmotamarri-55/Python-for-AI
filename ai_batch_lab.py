document_count = 10
processed = 0
max_documents = 11

if document_count > 0 and document_count <= max_documents:
    for i in range(1,document_count+1,1):
        print("Processing document ", i)
elif document_count > max_documents or document_count == 0 :
    print("Invalid count; no processing")