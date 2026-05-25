function ImageViewer({ imageUrl }) {

  return (

    <div className="image-viewer">

      {imageUrl ? (

        <img
          src={imageUrl}
          alt="Generated"
        />

      ) : (

        <p>No image yet</p>

      )}

    </div>
  );
}

export default ImageViewer;