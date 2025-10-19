import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Target, Users, Award, TrendingUp, Shield, Heart } from "lucide-react";
import { Link } from "react-router-dom";
import Footer from "@/components/Footer";
import aboutImage from "@/assets/About.png";

const About = () => {
  return (
    <div className="min-h-screen">
      {/* Hero Section with Background Image */}
      <section
        className="relative w-full py-0 bg-cover bg-center bg-no-repeat min-h-[60vh] flex items-end"
        style={{ backgroundImage: `url(${aboutImage})` }}>
        {/* Overlay for better text readability */}
        <div className="absolute inset-0 bg-black/60"></div>

        <div className="w-full px-4 sm:px-6 lg:px-8 relative z-10 pb-16">
          <div className="max-w-4xl mx-auto text-center space-y-6">
            <h1 className="text-4xl md:text-5xl font-light tracking-tight text-white">
              About ResuGenious
            </h1>
            <p className="text-xl text-white max-w-2xl mx-auto font-light leading-relaxed">
              Empowering professionals and students to create resumes that open
              doors to their dream careers
            </p>
          </div>
        </div>
      </section>

      {/* Mission Section */}
      <section className="py-20">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <div className="max-w-4xl mx-auto">
            <Card className="p-8 md:p-12 shadow-lg">
              <h2 className="text-3xl font-light mb-6">Our Mission</h2>
              <div className="prose prose-lg max-w-none">
                <p className="text-muted-foreground leading-relaxed mb-4 font-light">
                  At ResuGenious, we believe that everyone deserves a chance to
                  showcase their unique talents and experiences in the best
                  possible light. That's why we've created an intelligent resume
                  builder that combines cutting-edge technology with expert
                  career guidance.
                </p>
                <p className="text-muted-foreground leading-relaxed font-light">
                  Our platform transforms the often daunting task of resume
                  creation into a seamless, empowering experience. Whether
                  you're a recent graduate taking your first career steps or a
                  seasoned professional seeking new opportunities, ResuGenious
                  provides the tools and insights you need to craft a resume
                  that truly represents your potential.
                </p>
              </div>
            </Card>
          </div>
        </div>
      </section>

      {/* Values Section */}
      <section className="py-20 bg-background">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          {/* Header with gradient background */}
          <div className="text-center mb-16 py-12 rounded-lg bg-gradient-to-r from-primary to-accent">
            <h2 className="text-3xl md:text-4xl font-light mb-4 text-white">
              What We Stand For
            </h2>
            <p className="text-xl font-light text-white/90 max-w-2xl mx-auto">
              The principles that guide everything we do
            </p>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-3 gap-8 max-w-7xl mx-auto">
            <Card className="p-6 text-center hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-16 h-16 flex items-center justify-center mx-auto mb-4">
                <Target className="h-8 w-8 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">Excellence</h3>
              <p className="text-muted-foreground font-light">
                We strive for perfection in every resume we help create
              </p>
            </Card>

            <Card className="p-6 text-center hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-16 h-16 flex items-center justify-center mx-auto mb-4">
                <Users className="h-8 w-8 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">Accessibility</h3>
              <p className="text-muted-foreground font-light">
                Professional resume building should be available to everyone
              </p>
            </Card>

            <Card className="p-6 text-center hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-16 h-16 flex items-center justify-center mx-auto mb-4">
                <Award className="h-8 w-8 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">Quality</h3>
              <p className="text-muted-foreground font-light">
                Every template is crafted by industry experts
              </p>
            </Card>

            <Card className="p-6 text-center hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-16 h-16 flex items-center justify-center mx-auto mb-4">
                <TrendingUp className="h-8 w-8 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">Innovation</h3>
              <p className="text-muted-foreground font-light">
                Continuously improving with the latest AI technology
              </p>
            </Card>

            <Card className="p-6 text-center hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-16 h-16 flex items-center justify-center mx-auto mb-4">
                <Shield className="h-8 w-8 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">Privacy</h3>
              <p className="text-muted-foreground font-light">
                Your personal information is secure and protected at all times
              </p>
            </Card>

            <Card className="p-6 text-center hover:shadow-lg transition-shadow">
              <div className="rounded-full bg-primary/10 w-16 h-16 flex items-center justify-center mx-auto mb-4">
                <Heart className="h-8 w-8 text-primary" />
              </div>
              <h3 className="text-xl font-light mb-2">Support</h3>
              <p className="text-muted-foreground font-light">
                Dedicated customer support to help you every step of the way
              </p>
            </Card>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <Card className="bg-gradient-to-r from-primary to-accent p-12 text-center text-primary-foreground">
            <h2 className="text-3xl md:text-4xl font-light mb-4">
              Ready to Transform Your Career?
            </h2>
            <p className="text-xl mb-8 opacity-90 max-w-2xl mx-auto font-light">
              Join thousands of professionals who have successfully landed their
              dream jobs with ResuGenious
            </p>
            <Button size="lg" variant="secondary" asChild>
              <Link to="/auth">Get Started Today</Link>
            </Button>
          </Card>
        </div>
      </section>

      {/* Footer */}
      <Footer />
    </div>
  );
};

export default About;
