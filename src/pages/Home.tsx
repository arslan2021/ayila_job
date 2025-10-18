import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Textarea } from "@/components/ui/textarea";
import { Upload, Sparkles, FileText, CheckCircle, ChevronDown } from "lucide-react";
import { Link } from "react-router-dom";
import heroPortrait from "@/assets/hero-portrait.jpg";

const Home = () => {
  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative overflow-hidden bg-background min-h-screen flex items-center justify-center">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-20">
          <div className="max-w-5xl mx-auto text-center space-y-8">
            {/* Decorative element */}
            <div className="flex justify-center mb-4">
              <Sparkles className="h-16 w-16 text-primary animate-pulse" />
            </div>

            {/* Main heading with portrait */}
            <div className="relative inline-block">
              <h1 className="text-5xl md:text-7xl lg:text-8xl font-bold tracking-tight mb-8">
                <span className="relative">
                  Resu
                  {/* Circular portrait overlay */}
                  <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-32 h-32 md:w-40 md:h-40 rounded-full overflow-hidden border-4 border-background shadow-xl z-10">
                    <img
                      src={heroPortrait}
                      alt="Professional"
                      className="w-full h-full object-cover"
                    />
                  </div>
                  Genious
                </span>
              </h1>
            </div>

            {/* Tagline */}
            <div className="flex flex-wrap justify-center gap-6 text-lg md:text-xl font-medium text-muted-foreground pt-8">
              <span>Smart Resumes</span>
              <span>Expert Guidance</span>
              <span>Career Success</span>
            </div>

            {/* Scroll indicator */}
            <div className="pt-12 animate-bounce">
              <ChevronDown className="h-8 w-8 mx-auto text-muted-foreground" />
            </div>
          </div>
        </div>
      </section>

      {/* Brand Description Section */}
      <section className="py-20 bg-secondary/30">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <div className="max-w-3xl mx-auto text-center space-y-6">
            <h2 className="text-3xl md:text-4xl font-bold">Your Career, Perfectly Crafted</h2>
            <p className="text-xl text-muted-foreground leading-relaxed">
              ResuGenious is an intelligent resume builder designed to help professionals and students 
              create standout resumes in minutes. Leveraging smart templates and expert guidance, 
              ResuGenious transforms your experience and skills into a resume that opens doors to opportunities.
            </p>
            <div className="pt-6">
              <Button size="lg" variant="hero" asChild>
                <Link to="/auth">
                  <Upload className="h-5 w-5 mr-2" />
                  Get Started Free
                </Link>
              </Button>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-background">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold mb-4">Why Choose ResuGenious?</h2>
            <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
              Everything you need to create a resume that stands out
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            <Card className="p-6 hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-12 h-12 flex items-center justify-center mb-4">
                <Sparkles className="h-6 w-6 text-primary" />
              </div>
              <h3 className="text-xl font-semibold mb-2">AI-Powered</h3>
              <p className="text-muted-foreground">
                Intelligent suggestions and optimizations to make your resume shine
              </p>
            </Card>

            <Card className="p-6 hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-12 h-12 flex items-center justify-center mb-4">
                <FileText className="h-6 w-6 text-primary" />
              </div>
              <h3 className="text-xl font-semibold mb-2">Smart Templates</h3>
              <p className="text-muted-foreground">
                Professional templates designed by industry experts
              </p>
            </Card>

            <Card className="p-6 hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-12 h-12 flex items-center justify-center mb-4">
                <CheckCircle className="h-6 w-6 text-primary" />
              </div>
              <h3 className="text-xl font-semibold mb-2">Quick & Easy</h3>
              <p className="text-muted-foreground">
                Create stunning resumes in minutes, not hours
              </p>
            </Card>
          </div>
        </div>
      </section>

      {/* Resume Upload & Description Section */}
      <section className="py-20 bg-secondary/30">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <div className="max-w-3xl mx-auto">
            <div className="text-center mb-12">
              <h2 className="text-3xl md:text-4xl font-bold mb-4">Ready to Get Started?</h2>
              <p className="text-xl text-muted-foreground">
                Upload your existing resume or describe your experience
              </p>
            </div>

            <Card className="p-8">
              <div className="space-y-6">
                <div className="border-2 border-dashed border-border rounded-lg p-12 text-center hover:border-primary transition-colors cursor-pointer">
                  <Upload className="h-12 w-12 text-muted-foreground mx-auto mb-4" />
                  <h3 className="text-lg font-semibold mb-2">Upload Your Resume</h3>
                  <p className="text-sm text-muted-foreground mb-4">
                    Drag and drop your resume here, or click to browse
                  </p>
                  <Button variant="outline">Choose File</Button>
                </div>

                <div className="relative">
                  <div className="absolute inset-0 flex items-center">
                    <span className="w-full border-t border-border" />
                  </div>
                  <div className="relative flex justify-center text-xs uppercase">
                    <span className="bg-card px-2 text-muted-foreground">Or</span>
                  </div>
                </div>

                <div className="space-y-4">
                  <label htmlFor="description" className="text-sm font-medium">
                    Describe Your Experience
                  </label>
                  <Textarea
                    id="description"
                    placeholder="Tell us about your work experience, skills, education, and achievements. Be as detailed as you like - we'll help you craft it into a professional resume."
                    className="min-h-[200px] resize-none"
                  />
                  <Button className="w-full" size="lg" variant="hero">
                    <Sparkles className="h-5 w-5 mr-2" />
                    Generate My Resume
                  </Button>
                </div>
              </div>
            </Card>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;
