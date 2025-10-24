# PDF to Slides Streamlit App

A simple and intuitive web application built with Streamlit that converts PDF documents into PowerPoint presentations. Upload a PDF file, and the app will extract text from each page and create corresponding slides.

## Features

- 📄 **PDF Upload**: Upload PDF files through an intuitive drag-and-drop interface
- 🔄 **Text Extraction**: Automatically extracts text from PDF pages using PyPDF2
- 📊 **PowerPoint Generation**: Creates PowerPoint slides with extracted content
- ⚙️ **Customizable Settings**: Choose how many slides to create per PDF page
- 👀 **Preview**: Preview extracted text before conversion
- 💾 **Download**: Download the generated PowerPoint file directly
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd pdf_to_slides_streamlit
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to the URL shown in the terminal (usually `http://localhost:8501`)

## Usage

1. **Upload PDF**: Click on the file uploader or drag and drop a PDF file
2. **Configure Settings**: Use the sidebar to adjust slides per page (1-5 slides per PDF page)
3. **Preview**: Review the extracted text in the preview section
4. **Convert**: Click "Convert to PowerPoint Slides" to generate the presentation
5. **Download**: Download the generated `.pptx` file

## File Structure

```
pdf_to_slides_streamlit/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .streamlit/
│   └── secrets.toml      # Configuration file for sensitive data
└── README.md             # Project documentation
```

## Dependencies

- **Streamlit** (>=1.28.0): Web application framework
- **PyPDF2** (>=3.0.1): PDF text extraction
- **python-pptx** (>=0.6.21): PowerPoint file generation

## Configuration

The `.streamlit/secrets.toml` file is used for storing sensitive configuration data. Currently, it's set up with example configurations that you can customize based on your needs:

- API keys for external services
- Database connection settings
- Email service configuration

**Important**: Never commit the `secrets.toml` file to version control. Add it to your `.gitignore` file.

## How It Works

1. **PDF Processing**: The app uses PyPDF2 to read and extract text from each page of the uploaded PDF
2. **Text Organization**: Extracted text is organized by page number for easy reference
3. **Slide Creation**: For each page, the app creates PowerPoint slides using the python-pptx library
4. **Content Formatting**: Text is formatted with appropriate fonts and sizing for readability
5. **File Generation**: The final PowerPoint presentation is generated and made available for download

## Customization

### Adjusting Slide Layout
You can modify the slide layout in `app.py` by changing:
- Slide dimensions and positioning
- Font styles and sizes
- Text box positioning
- Title formatting

### Adding More Features
Some potential enhancements you could add:
- Image extraction from PDFs
- Table detection and formatting
- Custom slide templates
- Batch processing of multiple PDFs
- OCR for scanned PDFs

## Troubleshooting

### Common Issues

1. **"No text found in PDF"**: 
   - Ensure the PDF contains readable text (not just images)
   - Try with a different PDF file

2. **File upload errors**:
   - Check file size limits
   - Ensure the file is a valid PDF

3. **Memory issues with large PDFs**:
   - Process smaller PDFs or increase system memory
   - Consider implementing pagination for very large documents

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

If you encounter any issues or have questions, please:
1. Check the troubleshooting section above
2. Create an issue in the repository
3. Provide details about your environment and the problem you're experiencing

---

Made with ❤️ using Streamlit
