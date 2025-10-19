import { Link } from "react-router-dom";
import {
  Mail,
  Phone,
  MapPin,
  Facebook,
  X,
  Linkedin,
  Instagram,
} from "lucide-react";

const Footer = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="bg-black border-t border-gray-800">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {/* Company Info */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold text-white">ResuGenious</h3>
            <p className="text-sm text-gray-300 font-light">
              Your Career, Perfectly Crafted. Build standout resumes with
              AI-powered tools and expert guidance.
            </p>
            <div className="flex gap-4">
              <a
                href="https://www.facebook.com/people/Techsnip/61578113557022/"
                target="_blank"
                rel="noopener noreferrer"
                className="text-gray-400 hover:text-white transition-colors"
                aria-label="Facebook">
                <Facebook className="h-5 w-5" />
              </a>
              <a
                href="https://x.com/Techsnip01"
                target="_blank"
                rel="noopener noreferrer"
                className="text-gray-400 hover:text-white transition-colors"
                aria-label="X (formerly Twitter)">
                <X className="h-5 w-5" />
              </a>
              <a
                href="https://www.linkedin.com/company/techsnipofficial"
                target="_blank"
                rel="noopener noreferrer"
                className="text-gray-400 hover:text-white transition-colors"
                aria-label="LinkedIn">
                <Linkedin className="h-5 w-5" />
              </a>
              <a
                href="https://www.instagram.com/techsnipofficial/"
                target="_blank"
                rel="noopener noreferrer"
                className="text-gray-400 hover:text-white transition-colors"
                aria-label="Instagram">
                <Instagram className="h-5 w-5" />
              </a>
            </div>
          </div>

          {/* Quick Links */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold text-white">Quick Links</h3>
            <ul className="space-y-2 text-sm">
              <li>
                <Link
                  to="/"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  Home
                </Link>
              </li>
              <li>
                <Link
                  to="/about"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  About Us
                </Link>
              </li>
              <li>
                <Link
                  to="/about"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  Services
                </Link>
              </li>
              <li>
                <Link
                  to="/contact"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  Contact
                </Link>
              </li>
              <li>
                <Link
                  to="/auth"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  Sign In / Sign Up
                </Link>
              </li>
            </ul>
          </div>

          {/* Legal & Resources */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold text-white">
              Legal & Resources
            </h3>
            <ul className="space-y-2 text-sm">
              <li>
                <a
                  href="#"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  Privacy Policy
                </a>
              </li>
              <li>
                <a
                  href="#"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  Terms of Service
                </a>
              </li>
              <li>
                <a
                  href="#"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  Cookie Policy
                </a>
              </li>
              <li>
                <a
                  href="#"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  FAQ
                </a>
              </li>
              <li>
                <a
                  href="#"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  Blog
                </a>
              </li>
            </ul>
          </div>

          {/* Contact Info */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold text-white">Contact Us</h3>
            <ul className="space-y-3 text-sm">
              <li className="flex items-start gap-2">
                <Mail className="h-5 w-5 text-gray-400 flex-shrink-0 mt-0.5" />
                <a
                  href="mailto:resugenious@techsnip.com"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  resugenious@techsnip.com
                </a>
              </li>
              <li className="flex items-start gap-2">
                <Phone className="h-5 w-5 text-gray-400 flex-shrink-0 mt-0.5" />
                <a
                  href="tel:+92123456789"
                  className="text-gray-300 hover:text-white transition-colors font-light">
                  +92 123 456 789
                </a>
              </li>
              <li className="flex items-start gap-2">
                <MapPin className="h-5 w-5 text-gray-400 flex-shrink-0 mt-0.5" />
                <span className="text-gray-300 font-light">
                  Plot No. 94, Street 7
                  <br />
                  I-10/3 Sector, Islamabad, 44800
                  <br />
                  Pakistan
                </span>
              </li>
            </ul>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="mt-12 pt-8 border-t border-gray-800">
          <div className="flex flex-col items-center gap-4">
            <div className="flex gap-6 text-sm">
              <a
                href="#"
                className="text-gray-300 hover:text-white transition-colors font-light">
                Accessibility
              </a>
              <a
                href="#"
                className="text-gray-300 hover:text-white transition-colors font-light">
                Sitemap
              </a>
              <a
                href="#"
                className="text-gray-300 hover:text-white transition-colors font-light">
                Help Center
              </a>
            </div>
            <p className="text-sm text-gray-300 font-light text-center">
              © {currentYear} ResuGenious by TechSnip. All rights reserved.
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
