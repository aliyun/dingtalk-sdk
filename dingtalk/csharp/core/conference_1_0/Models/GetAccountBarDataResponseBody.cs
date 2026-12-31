// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetAccountBarDataResponseBody : TeaModel {
        [NameInMap("concurrentDataList")]
        [Validation(Required=false)]
        public List<GetAccountBarDataResponseBodyConcurrentDataList> ConcurrentDataList { get; set; }
        public class GetAccountBarDataResponseBodyConcurrentDataList : TeaModel {
            [NameInMap("key")]
            [Validation(Required=false)]
            public string Key { get; set; }

            [NameInMap("value")]
            [Validation(Required=false)]
            public string Value { get; set; }

        }

        [NameInMap("countDataList")]
        [Validation(Required=false)]
        public List<GetAccountBarDataResponseBodyCountDataList> CountDataList { get; set; }
        public class GetAccountBarDataResponseBodyCountDataList : TeaModel {
            [NameInMap("key")]
            [Validation(Required=false)]
            public string Key { get; set; }

            [NameInMap("value")]
            [Validation(Required=false)]
            public string Value { get; set; }

        }

        [NameInMap("durationDataList")]
        [Validation(Required=false)]
        public List<GetAccountBarDataResponseBodyDurationDataList> DurationDataList { get; set; }
        public class GetAccountBarDataResponseBodyDurationDataList : TeaModel {
            [NameInMap("key")]
            [Validation(Required=false)]
            public string Key { get; set; }

            [NameInMap("value")]
            [Validation(Required=false)]
            public string Value { get; set; }

        }

        [NameInMap("memberConcurrentDataList")]
        [Validation(Required=false)]
        public List<GetAccountBarDataResponseBodyMemberConcurrentDataList> MemberConcurrentDataList { get; set; }
        public class GetAccountBarDataResponseBodyMemberConcurrentDataList : TeaModel {
            [NameInMap("key")]
            [Validation(Required=false)]
            public string Key { get; set; }

            [NameInMap("value")]
            [Validation(Required=false)]
            public string Value { get; set; }

        }

        [NameInMap("memberDurationDataList")]
        [Validation(Required=false)]
        public List<GetAccountBarDataResponseBodyMemberDurationDataList> MemberDurationDataList { get; set; }
        public class GetAccountBarDataResponseBodyMemberDurationDataList : TeaModel {
            [NameInMap("key")]
            [Validation(Required=false)]
            public string Key { get; set; }

            [NameInMap("value")]
            [Validation(Required=false)]
            public string Value { get; set; }

        }

        [NameInMap("personDataList")]
        [Validation(Required=false)]
        public List<GetAccountBarDataResponseBodyPersonDataList> PersonDataList { get; set; }
        public class GetAccountBarDataResponseBodyPersonDataList : TeaModel {
            [NameInMap("key")]
            [Validation(Required=false)]
            public string Key { get; set; }

            [NameInMap("value")]
            [Validation(Required=false)]
            public string Value { get; set; }

        }

    }

}
