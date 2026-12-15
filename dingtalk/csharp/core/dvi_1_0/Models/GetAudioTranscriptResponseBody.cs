// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class GetAudioTranscriptResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public GetAudioTranscriptResponseBodyResult Result { get; set; }
        public class GetAudioTranscriptResponseBodyResult : TeaModel {
            [NameInMap("sentences")]
            [Validation(Required=false)]
            public List<GetAudioTranscriptResponseBodyResultSentences> Sentences { get; set; }
            public class GetAudioTranscriptResponseBodyResultSentences : TeaModel {
                [NameInMap("channel")]
                [Validation(Required=false)]
                public string Channel { get; set; }

                [NameInMap("endTime")]
                [Validation(Required=false)]
                public long? EndTime { get; set; }

                [NameInMap("startTime")]
                [Validation(Required=false)]
                public long? StartTime { get; set; }

                [NameInMap("text")]
                [Validation(Required=false)]
                public string Text { get; set; }

            }

            [NameInMap("status")]
            [Validation(Required=false)]
            public string Status { get; set; }

        }

    }

}
