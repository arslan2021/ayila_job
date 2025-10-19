import { useState } from "react";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Input } from "@/components/ui/input";
import { useToast } from "@/hooks/use-toast";
import { resumeAPI } from "@/lib/api";
import Footer from "@/components/Footer";
import { X, Download, Sparkles } from "lucide-react";
import uploadImage from "@/assets/Upload.png";

const UploadPage = () => {
  const { toast } = useToast();
  const [file, setFile] = useState<File | null>(null);
  const [jobDescription, setJobDescription] = useState("");
  const [uploading, setUploading] = useState(false);
  const [analyzing, setAnalyzing] = useState(false);
  const [generating, setGenerating] = useState(false);
  const [resumeId, setResumeId] = useState<number | null>(null);
  const [preview, setPreview] = useState<string>("");
  const [analysisResults, setAnalysisResults] = useState<any>(null);
  const [generatedResume, setGeneratedResume] = useState<any>(null);

  const onFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const f = e.target.files?.[0];
    if (!f) {
      setFile(null);
      return;
    }

    console.log("📁 File selected:", f.name, "Size:", f.size, "Type:", f.type);

    const ext = f.name.split(".").pop()?.toLowerCase();
    if (!ext || !["pdf", "docx"].includes(ext)) {
      toast({
        title: "Invalid file",
        description: "Only PDF or DOCX are allowed.",
        variant: "destructive",
        duration: 6000, // Show file validation error for 6 seconds
      });
      setFile(null);
      e.target.value = ""; // Clear the input
      return;
    }
    setFile(f);
  };

  const handleUpload = async () => {
    // Double-check file from both state and input
    const fileInput = document.getElementById("resume") as HTMLInputElement;
    const inputFile = fileInput?.files?.[0];

    console.log("🔍 File state:", file ? file.name : "null");
    console.log("🔍 Input file:", inputFile ? inputFile.name : "null");

    if (!file || !inputFile) {
      toast({
        title: "No file",
        description: "Please choose a resume file.",
        variant: "destructive",
        duration: 6000, // Show file missing error for 6 seconds
      });
      return;
    }

    // Use the file from input to ensure it's fresh
    const fileToUpload = inputFile;
    console.log(
      "📁 File to upload:",
      fileToUpload.name,
      "Size:",
      fileToUpload.size,
      "Type:",
      fileToUpload.type
    );
    const token = localStorage.getItem("access_token");
    console.log("Token before upload:", token ? "exists" : "missing");
    console.log("Token value:", token);

    try {
      setUploading(true);
      const res = await resumeAPI.upload(fileToUpload);
      const id = res.data.resume.id as number;
      setResumeId(id);
      setPreview(res.data.preview || "");
      toast({ title: "Uploaded", description: "Resume uploaded and parsed." });
    } catch (err: any) {
      console.error("Upload error:", err);
      console.error("Error response:", err?.response);
      console.error("Error data:", err?.response?.data);
      console.error("Error status:", err?.response?.status);
      console.error("Error headers:", err?.response?.headers);

      const msg = err?.response?.data?.error || "Upload failed";
      toast({
        title: "Upload error",
        description: `${msg} (Status: ${err?.response?.status || "unknown"})`,
        variant: "destructive",
        duration: 8000, // Show upload error for 8 seconds
      });
    } finally {
      setUploading(false);
    }
  };

  const handleRemoveFile = () => {
    setFile(null);
    setResumeId(null);
    setPreview("");
    // Reset the file input
    const fileInput = document.getElementById("resume") as HTMLInputElement;
    if (fileInput) {
      fileInput.value = "";
    }
    toast({
      title: "File removed",
      description: "Resume file has been removed.",
    });
  };

  const handleAnalyze = async () => {
    if (!resumeId) {
      toast({
        title: "Missing resume",
        description: "Upload a resume first.",
        variant: "destructive",
        duration: 6000, // Show missing resume error for 6 seconds
      });
      return;
    }
    if (jobDescription.trim().length < 50) {
      toast({
        title: "Job description too short",
        description: "Please provide at least 50 characters.",
        variant: "destructive",
        duration: 6000, // Show validation error for 6 seconds
      });
      return;
    }
    try {
      setAnalyzing(true);
      const res = await resumeAPI.analyze({
        resume_id: resumeId,
        job_description: jobDescription,
      });

      // Store the complete analysis results
      setAnalysisResults(res.data);

      toast({
        title: "Analysis complete",
        description: `ATS Score: ${Math.round(
          res.data.analysis.ats_score ?? 0
        )}%`,
      });
    } catch (err: any) {
      const msg = err?.response?.data?.error || "Analysis failed";
      toast({
        title: "Analyze error",
        description: msg,
        variant: "destructive",
        duration: 8000, // Show analysis error for 8 seconds
      });
    } finally {
      setAnalyzing(false);
    }
  };

  const handleGenerate = async () => {
    if (!resumeId) {
      toast({
        title: "Missing resume",
        description: "Upload a resume first.",
        variant: "destructive",
        duration: 6000,
      });
      return;
    }
    if (jobDescription.trim().length < 50) {
      toast({
        title: "Job description too short",
        description: "Please provide at least 50 characters.",
        variant: "destructive",
        duration: 6000,
      });
      return;
    }
    try {
      setGenerating(true);
      const res = await resumeAPI.generate({
        resume_id: resumeId,
        job_description: jobDescription,
        include_recommendations: true,
      });

      setGeneratedResume(res.data);
      setAnalysisResults(res.data); // Also update analysis results

      toast({
        title: "Resume Generated!",
        description: `Your optimized resume is ready for download. ATS Score: ${Math.round(
          res.data.analysis?.ats_score ?? 0
        )}%`,
      });
    } catch (err: any) {
      const msg = err?.response?.data?.error || "Generation failed";
      toast({
        title: "Generate error",
        description: msg,
        variant: "destructive",
        duration: 8000,
      });
    } finally {
      setGenerating(false);
    }
  };

  const handleDownload = async () => {
    if (!generatedResume?.filename) {
      toast({
        title: "No file to download",
        description: "Generate a resume first.",
        variant: "destructive",
        duration: 6000,
      });
      return;
    }

    try {
      const response = await resumeAPI.downloadGenerated(
        generatedResume.filename
      );

      if (!response.ok) {
        throw new Error(`Download failed: ${response.status}`);
      }

      // Create blob and download
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = generatedResume.filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);

      toast({
        title: "Download started",
        description: "Your optimized resume is downloading.",
      });
    } catch (err: any) {
      toast({
        title: "Download error",
        description: "Failed to download resume.",
        variant: "destructive",
        duration: 8000,
      });
    }
  };

  return (
    <>
      {/* Hero Section with Background Image */}
      <section
        className="relative w-full py-5 bg-cover bg-center bg-no-repeat min-h-[50vh] flex items-end"
        style={{ backgroundImage: `url(${uploadImage})` }}>
        {/* Overlay for better text readability */}
        <div className="absolute inset-0 bg-black/60"></div>

        <div className="w-full px-4 sm:px-6 lg:px-8 relative z-10 pb-16">
          <div className="max-w-4xl mx-auto text-center space-y-6">
            <h1 className="text-4xl md:text-5xl font-light tracking-tight text-white">
              Upload . Analyze . Generate
            </h1>
            <p className="text-xl text-white max-w-2xl mx-auto font-light leading-relaxed">
              Upload your resume and job description to get ATS analysis or
              generate an AI-optimized resume with enhanced content, missing
              keywords, and professional formatting ready for download.
            </p>
          </div>
        </div>
      </section>

      <div className="min-h-screen flex items-start justify-center bg-gradient-to-b from-background to-secondary/30 py-12 px-4">
        <div className="w-full max-w-3xl space-y-6">
          <Card className="p-6 space-y-6">
            <div className="space-y-2">
              <Label htmlFor="resume">Resume (PDF/DOCX)</Label>
              <div className="flex gap-2 items-start">
                <Input
                  id="resume"
                  type="file"
                  accept=".pdf,.docx"
                  onChange={onFileChange}
                  className="flex-1"
                />
                {file && (
                  <Button
                    variant="outline"
                    size="icon"
                    onClick={handleRemoveFile}
                    title="Remove file"
                    className="shrink-0">
                    <X className="h-4 w-4" />
                  </Button>
                )}
              </div>
              {file && (
                <p className="text-sm text-muted-foreground">
                  Selected: {file.name}
                </p>
              )}
              <Button
                onClick={handleUpload}
                disabled={uploading || !file}
                className="mt-2">
                {uploading ? "Uploading..." : "Upload Resume"}
              </Button>
            </div>

            {preview && (
              <div className="space-y-2">
                <Label>Parsed preview</Label>
                <div className="text-sm text-muted-foreground whitespace-pre-wrap max-h-48 overflow-auto border rounded p-3">
                  {preview}
                </div>
              </div>
            )}

            <div className="space-y-2">
              <Label htmlFor="jd">Job Description</Label>
              <Textarea
                id="jd"
                rows={8}
                placeholder="Paste the job description here..."
                value={jobDescription}
                onChange={(e) => setJobDescription(e.target.value)}
              />
            </div>

            <div className="flex gap-3 flex-wrap">
              <Button
                onClick={handleAnalyze}
                disabled={analyzing || !resumeId}
                variant="outline">
                {analyzing ? "Analyzing..." : "Analyze Resume vs Job"}
              </Button>
              <Button
                onClick={handleGenerate}
                disabled={generating || !resumeId}
                className="bg-gradient-to-r from-primary to-accent">
                <Sparkles className="h-4 w-4 mr-2" />
                {generating ? "Generating..." : "Generate Optimized Resume"}
              </Button>
            </div>
          </Card>

          {/* Analysis Results Section */}
          {analysisResults && (
            <Card className="p-6 space-y-6">
              <div className="space-y-4">
                <h2 className="text-2xl font-semibold">Analysis Results</h2>

                {/* ATS Score */}
                <div className="bg-gradient-to-r from-primary/10 to-accent/10 p-4 rounded-lg">
                  <h3 className="text-lg font-medium mb-2">ATS Score</h3>
                  <div className="text-3xl font-bold text-primary">
                    {Math.round(analysisResults.analysis?.ats_score ?? 0)}%
                  </div>
                  <p className="text-sm text-muted-foreground mt-1">
                    Resume compatibility with job requirements
                  </p>
                </div>

                {/* Keywords Section */}
                {analysisResults.analysis?.keywords && (
                  <div className="space-y-3">
                    <h3 className="text-lg font-medium">Keywords Analysis</h3>

                    {/* Matched Keywords */}
                    {analysisResults.analysis.keywords.matched?.length > 0 && (
                      <div>
                        <h4 className="text-md font-medium text-green-600 mb-2">
                          ✓ Matched Keywords (
                          {analysisResults.analysis.keywords.matched.length})
                        </h4>
                        <div className="flex flex-wrap gap-2">
                          {analysisResults.analysis.keywords.matched.map(
                            (keyword: any, index: number) => (
                              <span
                                key={index}
                                className="bg-green-100 text-green-800 px-2 py-1 rounded-md text-sm">
                                {typeof keyword === "string"
                                  ? keyword
                                  : keyword.text ||
                                    keyword.name ||
                                    String(keyword)}
                              </span>
                            )
                          )}
                        </div>
                      </div>
                    )}

                    {/* Missing Keywords */}
                    {analysisResults.analysis.keywords.missing?.length > 0 && (
                      <div>
                        <h4 className="text-md font-medium text-red-600 mb-2">
                          ✗ Missing Keywords (
                          {analysisResults.analysis.keywords.missing.length})
                        </h4>
                        <div className="flex flex-wrap gap-2">
                          {analysisResults.analysis.keywords.missing.map(
                            (keyword: any, index: number) => (
                              <span
                                key={index}
                                className="bg-red-100 text-red-800 px-2 py-1 rounded-md text-sm">
                                {typeof keyword === "string"
                                  ? keyword
                                  : keyword.text ||
                                    keyword.name ||
                                    String(keyword)}
                              </span>
                            )
                          )}
                        </div>
                      </div>
                    )}
                  </div>
                )}

                {/* Skills Section */}
                {analysisResults.analysis?.skills && (
                  <div className="space-y-3">
                    <h3 className="text-lg font-medium">Skills Analysis</h3>

                    {/* Matched Skills */}
                    {analysisResults.analysis.skills.matched?.length > 0 && (
                      <div>
                        <h4 className="text-md font-medium text-green-600 mb-2">
                          ✓ Matched Skills (
                          {analysisResults.analysis.skills.matched.length})
                        </h4>
                        <div className="flex flex-wrap gap-2">
                          {analysisResults.analysis.skills.matched.map(
                            (skill: any, index: number) => (
                              <span
                                key={index}
                                className="bg-blue-100 text-blue-800 px-2 py-1 rounded-md text-sm">
                                {typeof skill === "string"
                                  ? skill
                                  : skill.text || skill.name || String(skill)}
                              </span>
                            )
                          )}
                        </div>
                      </div>
                    )}

                    {/* Missing Skills */}
                    {analysisResults.analysis.skills.missing?.length > 0 && (
                      <div>
                        <h4 className="text-md font-medium text-orange-600 mb-2">
                          ! Recommended Skills (
                          {analysisResults.analysis.skills.missing.length})
                        </h4>
                        <div className="flex flex-wrap gap-2">
                          {analysisResults.analysis.skills.missing.map(
                            (skill: any, index: number) => (
                              <span
                                key={index}
                                className="bg-orange-100 text-orange-800 px-2 py-1 rounded-md text-sm">
                                {typeof skill === "string"
                                  ? skill
                                  : skill.text || skill.name || String(skill)}
                              </span>
                            )
                          )}
                        </div>
                      </div>
                    )}
                  </div>
                )}

                {/* Suggestions */}
                {analysisResults.analysis?.suggestions?.length > 0 && (
                  <div className="space-y-3">
                    <h3 className="text-lg font-medium">
                      Optimization Recommendations
                    </h3>
                    <ul className="space-y-2">
                      {analysisResults.analysis.suggestions.map(
                        (suggestion: any, index: number) => (
                          <li key={index} className="flex items-start gap-2">
                            <span className="text-primary text-sm mt-1">•</span>
                            <span className="text-sm">
                              {typeof suggestion === "string"
                                ? suggestion
                                : suggestion.message ||
                                  JSON.stringify(suggestion)}
                            </span>
                          </li>
                        )
                      )}
                    </ul>
                  </div>
                )}

                {/* Score Breakdown */}
                {analysisResults.analysis?.score_breakdown && (
                  <div className="space-y-3">
                    <h3 className="text-lg font-medium">Score Breakdown</h3>
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                      {Object.entries(
                        analysisResults.analysis.score_breakdown
                      ).map(([key, value]) => (
                        <div
                          key={key}
                          className="text-center p-3 bg-secondary/10 rounded-lg">
                          <div className="text-lg font-semibold">
                            {Math.round(value as number)}%
                          </div>
                          <div className="text-xs text-muted-foreground capitalize">
                            {key.replace("_", " ")}
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </Card>
          )}

          {/* Generated Resume Download Section */}
          {generatedResume && (
            <Card className="p-6 space-y-4">
              <div className="flex items-center justify-between">
                <div>
                  <h2 className="text-2xl font-semibold text-green-600">
                    ✓ Resume Generated Successfully!
                  </h2>
                  <p className="text-muted-foreground">
                    Your optimized resume is ready for download
                  </p>
                </div>
                <Button
                  onClick={handleDownload}
                  size="lg"
                  className="bg-green-600 hover:bg-green-700">
                  <Download className="h-4 w-4 mr-2" />
                  Download Optimized Resume
                </Button>
              </div>

              <div className="bg-gradient-to-r from-green-50 to-blue-50 p-4 rounded-lg">
                <h3 className="font-medium mb-2">What's Been Optimized:</h3>
                <ul className="text-sm space-y-1 text-muted-foreground">
                  <li>• Enhanced professional summary with missing keywords</li>
                  <li>• Added recommended skills based on job requirements</li>
                  <li>
                    • Improved experience descriptions with relevant terms
                  </li>
                  <li>• Included AI-powered optimization recommendations</li>
                  <li>• Professional formatting optimized for ATS systems</li>
                </ul>
              </div>

              {generatedResume.analysis && (
                <div className="text-center p-3 bg-primary/10 rounded-lg">
                  <div className="text-2xl font-bold text-primary">
                    {Math.round(generatedResume.analysis.ats_score ?? 0)}%
                  </div>
                  <p className="text-sm text-muted-foreground">
                    Optimized ATS Score
                  </p>
                </div>
              )}
            </Card>
          )}
        </div>
      </div>

      {/* Footer */}
      <Footer />
    </>
  );
};

export default UploadPage;
