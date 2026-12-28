import { Brain as Grain, Github } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-rice-800 text-rice-100">
      <div className="container py-12">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          <div>
            <div className="flex items-center space-x-2 mb-4">
              <Grain className="text-leaf-400" size={24} />
              <span className="text-xl font-semibold text-white">RiceDetect</span>
            </div>
            <p className="text-rice-200 mb-4">
              Measures rice grain lengths from a photo with OpenCV.
            </p>
            <div className="flex space-x-4">
              <a href="https://github.com/rajeev883/ricelengthdetector01" target="_blank" rel="noopener noreferrer" className="text-rice-300 hover:text-white transition-colors">
                <Github size={20} />
              </a>
            </div>
          </div>
          
          <div>
            <h3 className="text-white text-lg font-semibold mb-4">Quick Links</h3>
            <ul className="space-y-2">
              <li><a href="/" className="text-rice-300 hover:text-white transition-colors">Home</a></li>
              <li><a href="/contact" className="text-rice-300 hover:text-white transition-colors">About</a></li>
              <li><a href="https://github.com/rajeev883/ricelengthdetector01" target="_blank" rel="noopener noreferrer" className="text-rice-300 hover:text-white transition-colors">GitHub Repository</a></li>
            </ul>
          </div>
        </div>
        
        <div className="border-t border-rice-700 mt-8 pt-8 text-rice-400 text-sm text-center">
          <p>© {new Date().getFullYear()} Rice Grain Length Detection System. All rights reserved.</p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;