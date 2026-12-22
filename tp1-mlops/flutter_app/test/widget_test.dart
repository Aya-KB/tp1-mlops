import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_app/main.dart';

void main() {
  testWidgets('L application de détection de fraude se lance',
      (WidgetTester tester) async {
    await tester.pumpWidget(const ApplicationFraude());

    expect(find.text('Détection de fraude'), findsOneWidget);
    expect(find.text('Analyser la transaction'), findsOneWidget);
  });
}
