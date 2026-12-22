#include <string>

namespace log_line {
std::string message(std::string line) {
    return line.substr(line.find(" ")+1);
}

std::string log_level(std::string line) {
    // return the log level
    return line.substr(line.find("[")+1, (line.find("]")-1));
}

std::string reformat(std::string line) {
    // return the reformatted message
    std::string text = (log_line::message(line) + " (" + log_line::log_level(line) + ")");
    return text;
}
}  // namespace log_line
