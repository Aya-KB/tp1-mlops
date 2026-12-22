import 'dart:async';
import 'dart:convert';
import 'package:http/http.dart' as http;

class ServiceFraude {
  static const String apiUrl = 'http://127.0.0.1:8001/predict';

  static Future<Map<String, dynamic>> predire({
    required double montant,
    required int anciennete,
    required int freq24h,
    required int nuit,
  }) async {
    try {
      final response = await http
          .post(
            Uri.parse(apiUrl),
            headers: {'Content-Type': 'application/json'},
            body: jsonEncode({
              'montant': montant,
              'anciennete': anciennete,
              'freq_24h': freq24h,
              'nuit': nuit,
            }),
          )
          .timeout(const Duration(seconds: 10));

      if (response.statusCode == 200) {
        return jsonDecode(response.body) as Map<String, dynamic>;
      }

      throw Exception('Erreur API : ${response.statusCode}');
    } on TimeoutException {
      throw Exception('Délai dépassé : API trop lente.');
    } on http.ClientException {
      throw Exception('Impossible de contacter le serveur API.');
    } on FormatException {
      throw Exception('Réponse API invalide.');
    }
  }
}
