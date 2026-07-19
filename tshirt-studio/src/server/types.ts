export interface DesignBrief {
  title: string;
  description: string;
  keywords: string[];
  niches: string[];
  imagePrompt: string;
}

export interface GeneratedDesign extends DesignBrief {
  imageBase64: string;
}

export interface GenerateRequestBody {
  topic: string;
  style?: string;
  audience?: string;
}
