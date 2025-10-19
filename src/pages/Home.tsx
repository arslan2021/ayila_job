import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Textarea } from "@/components/ui/textarea";
import {
  Upload,
  FileText,
  CheckCircle,
  ChevronDown,
  Sparkles,
} from "lucide-react";
import { Link } from "react-router-dom";
import heroBg from "@/assets/bg.jpg";
import heroResume from "@/assets/hero-resume.jpg";
import Footer from "@/components/Footer";

const Home = () => {
  const scrollToBrand = () => {
    const el = document.getElementById("brand-desc");
    if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
  };

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section
        className="relative overflow-hidden min-h-screen flex items-center justify-center bg-cover bg-center"
        style={{ backgroundImage: `url(${heroBg})` }}>
        {/* Overlay for readability */}
        <div className="absolute inset-0 bg-black/50" aria-hidden="true" />

        <div className="relative container mx-auto px-4 sm:px-6 lg:px-8 py-20">
          <div className="max-w-5xl mx-auto text-center space-y-10">
            {/* Main heading */}
            <h1 className="text-5xl md:text-7xl lg:text-8xl font-light tracking-tight text-white drop-shadow">
              ResuGenious
            </h1>

            {/* Points with dots separator */}
            <div className="flex flex-wrap justify-center gap-6 text-lg md:text-xl font-light text-white/90">
              <span>Smart Resumes</span>
              <span>•</span>
              <span>Expert Guidance</span>
              <span>•</span>
              <span>Career Success</span>
            </div>

            {/* Scroll indicator (click to jump to paragraph) */}
            <button
              type="button"
              onClick={scrollToBrand}
              aria-label="Scroll to details"
              className="pt-8 mx-auto block text-white/80 hover:text-white transition-colors">
              <ChevronDown className="h-8 w-8 mx-auto animate-bounce" />
            </button>
          </div>
        </div>
      </section>

      {/* Brand Description Section */}
      <section id="brand-desc" className="py-20 bg-secondary/30">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <div className="max-w-4xl mx-auto text-center space-y-8">
            <h2 className="text-3xl md:text-4xl font-light tracking-wide">
              Your Career, Perfectly Crafted
            </h2>
            <div className="space-y-6 text-lg md:text-xl text-muted-foreground leading-relaxed font-light">
              <p>
                ResuGenious is an intelligent resume builder designed to help
                professionals and students create standout resumes in minutes.
                Leveraging smart templates and expert guidance, ResuGenious
                transforms your experience and skills into a resume that opens
                doors to opportunities.
              </p>
              <p>
                ResuGenious analyzes your resume against job descriptions,
                providing real-time ATS scoring and keyword optimization.
                Whether you're a recent graduate, career changer, or seasoned
                professional, we help you present your story in the most
                compelling way.
              </p>
            </div>
            <div className="pt-6">
              <Button size="lg" variant="hero" asChild>
                <Link to="/auth">Get Started Free</Link>
              </Button>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-background">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          {/* Header with background image */}
          <div
            className="relative text-center mb-16 py-12 rounded-lg bg-cover bg-center"
            style={{ backgroundImage: `url(${heroResume})` }}>
            {/* Overlay for readability */}
            <div
              className="absolute inset-0 bg-black/60 rounded-lg"
              aria-hidden="true"
            />

            <div className="relative">
              <h2 className="text-3xl md:text-4xl font-light mb-4 text-white">
                Why Choose ResuGenious?
              </h2>
              <p className="text-xl font-light text-white/80 max-w-2xl mx-auto">
                Everything you need to create a resume that stands out
              </p>
            </div>
          </div>

          {/* Feature Cards (no background) */}
          <div className="grid md:grid-cols-3 gap-8">
            <Card className="p-6 hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-12 h-12 flex items-center justify-center mb-4">
                <Sparkles className="h-6 w-6 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">AI-Powered</h3>
              <p className="text-muted-foreground font-light">
                Intelligent suggestions and optimizations to make your resume
                shine
              </p>
            </Card>

            <Card className="p-6 hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-12 h-12 flex items-center justify-center mb-4">
                <FileText className="h-6 w-6 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">Smart Templates</h3>
              <p className="text-muted-foreground font-light">
                Professional templates designed by industry experts
              </p>
            </Card>

            <Card className="p-6 hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-12 h-12 flex items-center justify-center mb-4">
                <CheckCircle className="h-6 w-6 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">Quick & Easy</h3>
              <p className="text-muted-foreground font-light">
                Create stunning resumes in minutes, not hours
              </p>
            </Card>
          </div>
        </div>
      </section>

      {/* Footer */}
      <Footer />
    </div>
  );
};

export default Home;
