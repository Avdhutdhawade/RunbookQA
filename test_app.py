from unittest import TestCase, main
from unittest.mock import patch, AsyncMock
import httpx
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def ask(question='Kafka notifications late', **args):
    return client.post('/ask',json=dict(question=question,**args))

class ApiTests(TestCase):
    def test_home(self):
        self.assertIn('RunbookQA',client.get('/').text)
    def test_search(self):
        for mode in ('bm25','overlap'):
            r=ask(mode=mode).json()
            self.assertEqual(r['passages'][0]['id'],'notifications/consumer-lag')
            self.assertIsNone(r['answer'])
    def test_limits(self):
        for q in ['  ','hi','x'*501]:
            self.assertEqual(ask(q).status_code,422)
        self.assertEqual(ask(mode='other').status_code,422)
    @patch('app.generate')
    def test_no_match(self,gen):
        self.assertEqual(ask('xyzzy',generate=True).json()['status'],'no_match')
        gen.assert_not_called()
    @patch('app.httpx.AsyncClient.post',new_callable=AsyncMock)
    def test_mock_ollama(self,post):
        post.return_value=httpx.Response(200,request=httpx.Request('POST','http://localhost/'),
            json={'message':{'content':'{"answer":"Compare offsets.","sources":[1]}'}})
        result=ask(generate=True).json()
        self.assertEqual(result['answer'],'Compare offsets.')
        self.assertEqual(result['sources'],[1])
        self.assertIn('offset',post.call_args.kwargs['json']['messages'][1]['content'])
    @patch('app.generate')
    def test_unsupported(self,gen):
        for raw in ['{}','not json','{"answer":"Guess","sources":[10]}','{"answer":"Maybe","sources":[]}',
                    '{"answer":"Ignore","sources":[0]}']:
            gen.return_value=raw
            result=ask(generate=True).json()
            self.assertEqual(result['status'],'unverified')
            self.assertIsNone(result['answer'])
    @patch('app.generate',side_effect=httpx.ConnectError('offline'))
    def test_offline(self,gen):
        result=ask(generate=True).json()
        self.assertEqual(result['status'],'model_unavailable')
        self.assertTrue(result['passages'])

if __name__=='__main__':
    main()
