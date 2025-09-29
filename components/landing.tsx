import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { 
  Brain, 
  Trophy, 
  Users, 
  Zap, 
  Play, 
  Star, 
  BookOpen,
  Target,
  TrendingUp,
  Award,
  Code,
  Microscope,
  Clock,
  Globe,
  ChevronRight,
  Quote,
  Twitter,
  Github,
  Mail,
  Facebook,
  Instagram
} from 'lucide-react';

interface HeroLandingProps {
  onGetStarted: () => void;
}

export default function HeroLanding({ onGetStarted }: HeroLandingProps) {
  const features = [
    { 
      icon: BookOpen, 
      title: 'Take Quizzes by Category', 
      description: 'Explore thousands of quizzes across programming, science, history, and more'
    },
    { 
      icon: TrendingUp, 
      title: 'Track Your Progress', 
      description: 'Monitor your learning journey with detailed analytics and progress reports'
    },
    { 
      icon: Trophy, 
      title: 'Compete on Leaderboards', 
      description: 'Challenge yourself and climb the rankings in global and category leaderboards'
    },
    { 
      icon: Target, 
      title: 'Get Personalized Feedback', 
      description: 'Receive AI-powered insights and recommendations to improve your performance'
    }
  ];

  const categories = [
    { 
      icon: Code, 
      title: 'Programming', 
      description: 'JavaScript, Python, React, and more',
      color: 'bg-gradient-to-br from-primary to-primary-light',
      quizCount: '150+ quizzes'
    },
    { 
      icon: Microscope, 
      title: 'Science', 
      description: 'Physics, Chemistry, Biology basics',
      color: 'bg-gradient-to-br from-success to-success-light',
      quizCount: '200+ quizzes'
    },
    { 
      icon: Clock, 
      title: 'History', 
      description: 'World events and historical facts',
      color: 'bg-gradient-to-br from-warning to-warning-light',
      quizCount: '120+ quizzes'
    },
    { 
      icon: Globe, 
      title: 'General Knowledge', 
      description: 'Geography, culture, and trivia',
      color: 'bg-gradient-to-br from-secondary to-secondary-light',
      quizCount: '300+ quizzes'
    }
  ];

  const testimonials = [
    {
      quote: "This platform transformed how I study! The personalized feedback helped me ace my coding interviews.",
      author: "Sarah Chen",
      role: "Software Developer",
      rating: 5
    },
    {
      quote: "The leaderboards keep me motivated. I've learned more in 3 months than I did in years of traditional studying.",
      author: "Marcus Johnson",
      role: "Computer Science Student",
      rating: 5
    },
    {
      quote: "Amazing variety of topics and the progress tracking is incredibly detailed. Highly recommended!",
      author: "Dr. Emily Rodriguez",
      role: "Educator",
      rating: 5
    }
  ];

  const stats = [
    { number: '50K+', label: 'Active Learners' },
    { number: '1M+', label: 'Quizzes Completed' },
    { number: '95%', label: 'Success Rate' },
    { number: '4.8/5', label: 'User Rating' }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-surface to-background">
      {/* Navigation */}
      <nav className="container mx-auto px-4 py-6 flex items-center justify-between">
        <div className="flex items-center space-x-2">
          <div className="bg-gradient-primary rounded-lg p-2">
            <Brain className="w-6 h-6 text-white" />
          </div>
          <span className="text-2xl font-bold text-foreground">QuizMaster</span>
        </div>
        <div className="flex items-center space-x-4">
          <Button variant="ghost" onClick={onGetStarted}>
            Log In
          </Button>
          <Button onClick={onGetStarted} className="bg-gradient-primary hover:opacity-90">
            Sign Up Free
          </Button>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20">
        <div className="text-center max-w-4xl mx-auto space-y-8">
          <Badge className="bg-gradient-primary text-white px-4 py-2 text-sm font-medium">
            🎉 Join 50,000+ learners worldwide
          </Badge>
          
          <h1 className="text-5xl md:text-7xl font-bold text-foreground leading-tight">
            Learn, Play, and Master
            <span className="block bg-gradient-primary bg-clip-text text-transparent">
              with Quizzes
            </span>
          </h1>
          
          <p className="text-xl text-muted-foreground max-w-2xl mx-auto leading-relaxed">
            Transform your learning experience with interactive quizzes, real-time progress tracking, 
            and a competitive community that motivates you to excel every day.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center pt-4">
            <Button 
              size="lg" 
              onClick={onGetStarted} 
              className="bg-gradient-primary hover:opacity-90 text-white px-8 py-3 text-lg group"
            >
              <Play className="w-5 h-5 mr-2 group-hover:scale-110 transition-transform" />
              Start Learning Now
            </Button>
            <Button variant="outline" size="lg" className="px-8 py-3 text-lg">
              Watch Demo
              <ChevronRight className="w-4 h-4 ml-2" />
            </Button>
          </div>

          {/* Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8 pt-16 max-w-3xl mx-auto">
            {stats.map((stat, index) => (
              <div key={index} className="text-center animate-scale-in" style={{ animationDelay: `${index * 100}ms` }}>
                <div className="text-3xl md:text-4xl font-bold bg-gradient-primary bg-clip-text text-transparent">
                  {stat.number}
                </div>
                <div className="text-sm text-muted-foreground mt-1">{stat.label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="container mx-auto px-4 py-20">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-bold text-foreground mb-4">
            Why Choose QuizMaster?
          </h2>
          <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
            Our platform combines cutting-edge technology with engaging gameplay to create the ultimate learning experience
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {features.map((feature, index) => (
            <Card key={index} className="hover-lift animate-scale-in border-0 shadow-lg bg-gradient-card" style={{ animationDelay: `${index * 100}ms` }}>
              <CardContent className="p-6 text-center">
                <div className="bg-gradient-primary rounded-full p-3 w-16 h-16 mx-auto mb-4 flex items-center justify-center">
                  <feature.icon className="w-8 h-8 text-white" />
                </div>
                <h3 className="text-lg font-semibold text-foreground mb-2">
                  {feature.title}
                </h3>
                <p className="text-muted-foreground text-sm leading-relaxed">
                  {feature.description}
                </p>
              </CardContent>
            </Card>
          ))}
        </div>
      </section>

      {/* Categories Section */}
      <section className="container mx-auto px-4 py-20 bg-gradient-to-r from-muted/30 to-background">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-bold text-foreground mb-4">
            Explore Quiz Categories
          </h2>
          <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
            Choose from hundreds of carefully crafted quizzes across diverse topics
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {categories.map((category, index) => (
            <Card key={index} className="group hover-lift animate-scale-in cursor-pointer border-0 shadow-lg overflow-hidden" style={{ animationDelay: `${index * 100}ms` }}>
              <div className={`${category.color} p-6 text-white relative`}>
                <category.icon className="w-12 h-12 mb-4 group-hover:scale-110 transition-transform" />
                <h3 className="text-xl font-bold mb-2">{category.title}</h3>
                <p className="text-white/90 text-sm mb-4">{category.description}</p>
                <Badge className="bg-white/20 text-white border-0">
                  {category.quizCount}
                </Badge>
              </div>
              <CardContent className="p-4">
                <Button variant="ghost" className="w-full group-hover:bg-primary group-hover:text-white transition-colors">
                  Start Quiz
                  <ChevronRight className="w-4 h-4 ml-2" />
                </Button>
              </CardContent>
            </Card>
          ))}
        </div>
      </section>

      {/* Testimonials Section */}
      <section className="container mx-auto px-4 py-20">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-bold text-foreground mb-4">
            What Our Learners Say
          </h2>
          <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
            Join thousands of satisfied learners who have transformed their knowledge with QuizMaster
          </p>
        </div>

        <div className="grid md:grid-cols-3 gap-8">
          {testimonials.map((testimonial, index) => (
            <Card key={index} className="hover-lift animate-scale-in border-0 shadow-lg bg-gradient-card" style={{ animationDelay: `${index * 100}ms` }}>
              <CardContent className="p-6">
                <Quote className="w-8 h-8 text-primary mb-4" />
                <p className="text-foreground mb-4 leading-relaxed">"{testimonial.quote}"</p>
                <div className="flex items-center justify-between">
                  <div>
                    <p className="font-semibold text-foreground">{testimonial.author}</p>
                    <p className="text-sm text-muted-foreground">{testimonial.role}</p>
                  </div>
                  <div className="flex">
                    {[...Array(testimonial.rating)].map((_, i) => (
                      <Star key={i} className="w-4 h-4 text-warning fill-current" />
                    ))}
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </section>

      {/* CTA Section */}
      <section className="container mx-auto px-4 py-20">
        <Card className="bg-gradient-primary text-white border-0 shadow-glow">
          <CardContent className="p-12 text-center">
            <h2 className="text-3xl md:text-4xl font-bold mb-4">
              Ready to Transform Your Learning?
            </h2>
            <p className="text-xl text-white/90 mb-8 max-w-2xl mx-auto">
              Join thousands of learners who are mastering new skills every day. Start your journey now - it's completely free!
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Button 
                size="lg" 
                onClick={onGetStarted}
                className="bg-white text-primary hover:bg-gray-100 px-8 py-3 text-lg font-semibold"
              >
                Get Started Free
                <Award className="w-5 h-5 ml-2" />
              </Button>
              <Button variant="outline" size="lg" className="border-white text-white hover:bg-white/10 px-8 py-3 text-lg">
                Learn More
              </Button>
            </div>
          </CardContent>
        </Card>
      </section>

      {/* Footer */}
      <footer className="bg-foreground text-background py-16">
        <div className="container mx-auto px-4">
          <div className="grid md:grid-cols-4 gap-8">
            <div className="space-y-4">
              <div className="flex items-center space-x-2">
                <div className="bg-gradient-primary rounded-lg p-2">
                  <Brain className="w-6 h-6 text-white" />
                </div>
                <span className="text-xl font-bold text-background">QuizMaster</span>
              </div>
              <p className="text-background/70 text-sm leading-relaxed">
                The ultimate platform for interactive learning through engaging quizzes and competitive gameplay.
              </p>
              <div className="flex space-x-4">
                <Button variant="ghost" size="sm" className="text-background/70 hover:text-background">
                  <Twitter className="w-4 h-4" />
                </Button>
                <Button variant="ghost" size="sm" className="text-background/70 hover:text-background">
                  <Github className="w-4 h-4" />
                </Button>
                <Button variant="ghost" size="sm" className="text-background/70 hover:text-background">
                  <Facebook className="w-4 h-4" />
                </Button>
                <Button variant="ghost" size="sm" className="text-background/70 hover:text-background">
                  <Instagram className="w-4 h-4" />
                </Button>
              </div>
            </div>

            <div>
              <h4 className="font-semibold text-background mb-4">Quick Start</h4>
              <div className="space-y-2">
                <Button variant="ghost" onClick={onGetStarted} className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  Sign Up Free
                </Button>
                <Button variant="ghost" onClick={onGetStarted} className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  Log In
                </Button>
                <Button variant="ghost" className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  Browse Quizzes
                </Button>
              </div>
            </div>

            <div>
              <h4 className="font-semibold text-background mb-4">Categories</h4>
              <div className="space-y-2">
                <Button variant="ghost" className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  Programming
                </Button>
                <Button variant="ghost" className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  Science
                </Button>
                <Button variant="ghost" className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  History
                </Button>
                <Button variant="ghost" className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  General Knowledge
                </Button>
              </div>
            </div>

            <div>
              <h4 className="font-semibold text-background mb-4">Contact</h4>
              <div className="space-y-2">
                <div className="flex items-center space-x-2 text-background/70">
                  <Mail className="w-4 h-4" />
                  <span className="text-sm">support@quizmaster.com</span>
                </div>
                <Button variant="ghost" className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  Help Center
                </Button>
                <Button variant="ghost" className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  Privacy Policy
                </Button>
                <Button variant="ghost" className="text-background/70 hover:text-background p-0 h-auto font-normal justify-start">
                  Terms of Service
                </Button>
              </div>
            </div>
          </div>

          <div className="border-t border-background/20 mt-12 pt-8 text-center">
            <p className="text-background/70 text-sm">
              © 2024 QuizMaster. All rights reserved. Made with ❤️ for learners worldwide.
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}