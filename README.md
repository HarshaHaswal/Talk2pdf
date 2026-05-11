# Talk2PDF 📄💬

A full-stack application that allows you to chat with your PDF documents using Retrieval-Augmented Generation (RAG) powered by OpenAI's language models.

## Features 🚀

- **PDF Upload**: Easy drag-and-drop interface for uploading PDF files
- **Document Preview**: View PDF documents with zoom and navigation controls
- **AI-Powered Chat**: Ask questions about your documents and get intelligent responses
- **RAG Technology**: Uses vector embeddings and semantic search for accurate context retrieval
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Dark Mode**: Built-in dark mode support

## Tech Stack 🛠️

### Frontend
- **Framework**: Next.js 14+ with TypeScript
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **HTTP Client**: Fetch API

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11+
- **LLM**: OpenAI GPT-3.5 Turbo
- **Vector Store**: Chroma
- **PDF Processing**: PyPDF
- **Text Splitting**: LangChain

### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Vector Database**: Chroma
- **API Server**: Uvicorn

## Project Structure 📁

```
talk2pdf/
│
├── frontend/                 # Next.js Application
│   ├── app/                 # App Router
│   │   └── page.tsx         # Main page
│   ├── src/
│   │   └── components/      # React components
│   │       ├── FileUploader.tsx
│   │       ├── PDFViewer.tsx
│   │       └── Chat.tsx
│   ├── public/              # Static files
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   ├── Dockerfile
│   └── .env.example
│
├── backend/                  # FastAPI Application
│   ├── app/
│   │   ├── api/             # API Routes
│   │   │   ├── health.py
│   │   │   ├── documents.py
│   │   │   └── chat.py
│   │   ├── services/        # Business Logic
│   │   │   ├── pdf_service.py
│   │   │   └── rag_service.py
│   │   ├── models/          # Pydantic Models
│   │   │   └── schemas.py
│   │   ├── core/            # Configuration
│   │   │   └── config.py
│   │   ├── rag/             # RAG Logic
│   │   └── main.py          # FastAPI Application
│   ├── vectorstore/         # Vector Database Storage
│   ├── uploads/             # PDF Uploads
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .env.example
│   └── .gitignore
│
├── docker-compose.yml       # Docker Compose Configuration
├── README.md                # This file
└── .gitignore
```

## Getting Started 🎯

### Prerequisites
- Docker & Docker Compose (recommended)
- Or: Python 3.11+, Node.js 18+
- OpenAI API key

### Setup with Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/talk2pdf.git
   cd talk2pdf
   ```

2. **Create environment files**
   ```bash
   # Backend
   cp backend/.env.example backend/.env
   # Add your OpenAI API key to backend/.env
   
   # Frontend
   cp frontend/.env.example frontend/.env
   ```

3. **Run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Setup Locally

#### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

5. **Run the server**
   ```bash
   uvicorn app.main:app --reload
   ```

#### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   ```

4. **Run development server**
   ```bash
   npm run dev
   ```

5. **Open in browser**
   ```
   http://localhost:3000
   ```

## API Documentation 📚

### Base URL
```
http://localhost:8000/api/v1
```

### Endpoints

#### Health Check
```
GET /health
```

#### Document Management
```
POST /documents/upload
- Upload a PDF file
- Returns: document_id, filename, size, pages, upload_time

DELETE /documents/{document_id}
- Delete a document
```

#### Chat
```
POST /chat/message
- Request body: { message: string, document_id: string }
- Response: { response: string, sources: string[], document_id: string }
```

### API Documentation
Interactive API documentation available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Configuration 🔧

### Backend Configuration
Edit `backend/.env` to customize:
- `OPENAI_API_KEY`: Your OpenAI API key
- `MODEL_NAME`: LLM model (default: gpt-3.5-turbo)
- `TEMPERATURE`: Response creativity (0-1)
- `CHUNK_SIZE`: PDF text chunk size
- `MAX_UPLOAD_SIZE`: Maximum file size in bytes

### Frontend Configuration
Edit `frontend/.env` to customize:
- `NEXT_PUBLIC_API_URL`: Backend API URL

## Development 👨‍💻

### Running Tests
```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

### Building for Production

**Docker**
```bash
docker-compose -f docker-compose.yml up -d
```

**Local**
```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Frontend
cd frontend
npm run build
npm start
```

## Troubleshooting 🔍

### Issue: "OpenAI API key not found"
- Ensure you've created `.env` files with your OpenAI API key

### Issue: "Failed to upload document"
- Check file size doesn't exceed `MAX_UPLOAD_SIZE`
- Ensure the file is a valid PDF

### Issue: "CORS errors"
- Verify `NEXT_PUBLIC_API_URL` matches your backend URL
- Check backend CORS configuration

### Issue: "Vector database connection failed"
- Ensure Chroma service is running: `docker-compose ps`
- Check vectorstore directory permissions

## Performance Tips ⚡

- **Chunking**: Increase `CHUNK_SIZE` for faster processing of large documents
- **Temperature**: Lower values (0.3-0.5) for more consistent responses
- **Retrieval**: Adjust `TOP_K_RETRIEVAL` for balance between speed and accuracy

## Contributing 🤝

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License 📄

This project is licensed under the MIT License - see the LICENSE file for details.

## Support 💬

For support, email support@talk2pdf.com or open an issue in the repository.

## Roadmap 🗺️

- [ ] Support for multiple document types (Word, Excel, PowerPoint)
- [ ] Document summarization
- [ ] Export chat history
- [ ] User authentication and multi-user support
- [ ] Advanced search filters
- [ ] Document tagging and organization
- [ ] Collaborative chat
- [ ] Integration with more LLM providers

## Changelog 📝

### Version 1.0.0
- Initial release
- PDF upload and preview
- AI-powered chat with RAG
- Docker deployment support

---

**Made with ❤️ by the Talk2PDF Team**
