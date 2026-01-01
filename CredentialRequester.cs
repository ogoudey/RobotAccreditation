using UnityEngine;
using UnityEngine.Networking;
using System.Collections;
using System.Text;

/*

1. Scan robot

2. Get credentials (<<< this script)

3. Present credentials

*/
public class CredentialRequester : MonoBehaviour
{
    [Header("Robot Selection")]
    public GameObject robotObject;

    [Header("Server Settings")]
    public string serverUrl = "http://localhost:5000/get_credentials";

    void Start()
    {
        if (robotObject == null)
        {
            Debug.LogError("No robot GameObject assigned.");
            return;
        }

        // Look for a component that has an ID field
        RobotID identity = robotObject.GetComponent<RobotID>();
        if (identity == null)
        {
            Debug.LogError("Selected GameObject has no RobotID component.");
            return;
        }

        if (string.IsNullOrEmpty(identity.ID))
        {
            Debug.LogError("RobotID is empty.");
            return;
        }

        StartCoroutine(RequestCredentials(identity.ID));
    }

    IEnumerator RequestCredentials(string robotID)
    {
        // Create JSON payload
        string jsonPayload = $"{{\"robot_id\": \"{robotID}\"}}";
        byte[] bodyRaw = Encoding.UTF8.GetBytes(jsonPayload);

        using (UnityWebRequest request = new UnityWebRequest(serverUrl, "POST"))
        {
            request.uploadHandler = new UploadHandlerRaw(bodyRaw);
            request.downloadHandler = new DownloadHandlerBuffer();
            request.SetRequestHeader("Content-Type", "application/json");

            yield return request.SendWebRequest();

            if (request.result != UnityWebRequest.Result.Success)
            {
                Debug.LogError($"Credential request failed: {request.error}");
                yield break;
            }

            string response = request.downloadHandler.text;
            Debug.Log($"Received credential: {response}");

            // Optional: parse or forward response here
        }
    }
}
