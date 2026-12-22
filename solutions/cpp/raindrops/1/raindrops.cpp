#include "raindrops.h"
#include <string>

namespace raindrops {
std::string convert(int value){
    std::string text = "";
    if (value % 3 == 0){
        text = text + "Pling";
    } 
    if (value % 5 == 0) {
        text = text + "Plang";
    }
    if (value % 7 == 0) {
        text = text + "Plong";
    }
    if (text == ""){
        text += std::to_string(value);
    }
    return text;
}
}  // namespace raindrops
