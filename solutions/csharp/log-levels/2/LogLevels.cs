static class LogLine
{
    public static string Message(string logLine)
    {
        logLine = logLine.Substring(logLine.IndexOf(" ")).Trim();
        return logLine;
    }

    public static string LogLevel(string logLine)
    {
        int start = logLine.IndexOf("[") + 1;
        int length = logLine.IndexOf("]") - start;
        
        logLine = logLine.Substring(start, length).ToLower();
        return logLine;
    }

    public static string Reformat(string logLine)
    {
        string first = Message(logLine);
        first = char.ToUpper(first[0]) + first[1..];
        string second = LogLevel(logLine);
        return $"{first} ({second})";
    }
}
