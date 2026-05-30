import LeafHeaderImage from "../Components/Assets/BananaaLeaf_header.jpeg";
import FruitHeaderImage from "../Components/Assets/banana_header.png";

export const detectorConfig = {
  leaf: {
    title: "Banana Leaf Disease Detector",
    headerImage: LeafHeaderImage,
    endpoint: "uploadfile/leaf/"   
  },
  fruit: {
    title: "Banana Fruit Disease Detector",
    headerImage: FruitHeaderImage,
    endpoint: "uploadfile/fruit/"
  }
};
