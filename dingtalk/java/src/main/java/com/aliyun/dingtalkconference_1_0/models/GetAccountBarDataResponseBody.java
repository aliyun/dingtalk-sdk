// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountBarDataResponseBody extends TeaModel {
    @NameInMap("concurrentDataList")
    public java.util.List<GetAccountBarDataResponseBodyConcurrentDataList> concurrentDataList;

    @NameInMap("countDataList")
    public java.util.List<GetAccountBarDataResponseBodyCountDataList> countDataList;

    @NameInMap("durationDataList")
    public java.util.List<GetAccountBarDataResponseBodyDurationDataList> durationDataList;

    @NameInMap("memberConcurrentDataList")
    public java.util.List<GetAccountBarDataResponseBodyMemberConcurrentDataList> memberConcurrentDataList;

    @NameInMap("memberDurationDataList")
    public java.util.List<GetAccountBarDataResponseBodyMemberDurationDataList> memberDurationDataList;

    @NameInMap("personDataList")
    public java.util.List<GetAccountBarDataResponseBodyPersonDataList> personDataList;

    public static GetAccountBarDataResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetAccountBarDataResponseBody self = new GetAccountBarDataResponseBody();
        return TeaModel.build(map, self);
    }

    public GetAccountBarDataResponseBody setConcurrentDataList(java.util.List<GetAccountBarDataResponseBodyConcurrentDataList> concurrentDataList) {
        this.concurrentDataList = concurrentDataList;
        return this;
    }
    public java.util.List<GetAccountBarDataResponseBodyConcurrentDataList> getConcurrentDataList() {
        return this.concurrentDataList;
    }

    public GetAccountBarDataResponseBody setCountDataList(java.util.List<GetAccountBarDataResponseBodyCountDataList> countDataList) {
        this.countDataList = countDataList;
        return this;
    }
    public java.util.List<GetAccountBarDataResponseBodyCountDataList> getCountDataList() {
        return this.countDataList;
    }

    public GetAccountBarDataResponseBody setDurationDataList(java.util.List<GetAccountBarDataResponseBodyDurationDataList> durationDataList) {
        this.durationDataList = durationDataList;
        return this;
    }
    public java.util.List<GetAccountBarDataResponseBodyDurationDataList> getDurationDataList() {
        return this.durationDataList;
    }

    public GetAccountBarDataResponseBody setMemberConcurrentDataList(java.util.List<GetAccountBarDataResponseBodyMemberConcurrentDataList> memberConcurrentDataList) {
        this.memberConcurrentDataList = memberConcurrentDataList;
        return this;
    }
    public java.util.List<GetAccountBarDataResponseBodyMemberConcurrentDataList> getMemberConcurrentDataList() {
        return this.memberConcurrentDataList;
    }

    public GetAccountBarDataResponseBody setMemberDurationDataList(java.util.List<GetAccountBarDataResponseBodyMemberDurationDataList> memberDurationDataList) {
        this.memberDurationDataList = memberDurationDataList;
        return this;
    }
    public java.util.List<GetAccountBarDataResponseBodyMemberDurationDataList> getMemberDurationDataList() {
        return this.memberDurationDataList;
    }

    public GetAccountBarDataResponseBody setPersonDataList(java.util.List<GetAccountBarDataResponseBodyPersonDataList> personDataList) {
        this.personDataList = personDataList;
        return this;
    }
    public java.util.List<GetAccountBarDataResponseBodyPersonDataList> getPersonDataList() {
        return this.personDataList;
    }

    public static class GetAccountBarDataResponseBodyConcurrentDataList extends TeaModel {
        @NameInMap("key")
        public String key;

        @NameInMap("value")
        public String value;

        public static GetAccountBarDataResponseBodyConcurrentDataList build(java.util.Map<String, ?> map) throws Exception {
            GetAccountBarDataResponseBodyConcurrentDataList self = new GetAccountBarDataResponseBodyConcurrentDataList();
            return TeaModel.build(map, self);
        }

        public GetAccountBarDataResponseBodyConcurrentDataList setKey(String key) {
            this.key = key;
            return this;
        }
        public String getKey() {
            return this.key;
        }

        public GetAccountBarDataResponseBodyConcurrentDataList setValue(String value) {
            this.value = value;
            return this;
        }
        public String getValue() {
            return this.value;
        }

    }

    public static class GetAccountBarDataResponseBodyCountDataList extends TeaModel {
        @NameInMap("key")
        public String key;

        @NameInMap("value")
        public String value;

        public static GetAccountBarDataResponseBodyCountDataList build(java.util.Map<String, ?> map) throws Exception {
            GetAccountBarDataResponseBodyCountDataList self = new GetAccountBarDataResponseBodyCountDataList();
            return TeaModel.build(map, self);
        }

        public GetAccountBarDataResponseBodyCountDataList setKey(String key) {
            this.key = key;
            return this;
        }
        public String getKey() {
            return this.key;
        }

        public GetAccountBarDataResponseBodyCountDataList setValue(String value) {
            this.value = value;
            return this;
        }
        public String getValue() {
            return this.value;
        }

    }

    public static class GetAccountBarDataResponseBodyDurationDataList extends TeaModel {
        @NameInMap("key")
        public String key;

        @NameInMap("value")
        public String value;

        public static GetAccountBarDataResponseBodyDurationDataList build(java.util.Map<String, ?> map) throws Exception {
            GetAccountBarDataResponseBodyDurationDataList self = new GetAccountBarDataResponseBodyDurationDataList();
            return TeaModel.build(map, self);
        }

        public GetAccountBarDataResponseBodyDurationDataList setKey(String key) {
            this.key = key;
            return this;
        }
        public String getKey() {
            return this.key;
        }

        public GetAccountBarDataResponseBodyDurationDataList setValue(String value) {
            this.value = value;
            return this;
        }
        public String getValue() {
            return this.value;
        }

    }

    public static class GetAccountBarDataResponseBodyMemberConcurrentDataList extends TeaModel {
        @NameInMap("key")
        public String key;

        @NameInMap("value")
        public String value;

        public static GetAccountBarDataResponseBodyMemberConcurrentDataList build(java.util.Map<String, ?> map) throws Exception {
            GetAccountBarDataResponseBodyMemberConcurrentDataList self = new GetAccountBarDataResponseBodyMemberConcurrentDataList();
            return TeaModel.build(map, self);
        }

        public GetAccountBarDataResponseBodyMemberConcurrentDataList setKey(String key) {
            this.key = key;
            return this;
        }
        public String getKey() {
            return this.key;
        }

        public GetAccountBarDataResponseBodyMemberConcurrentDataList setValue(String value) {
            this.value = value;
            return this;
        }
        public String getValue() {
            return this.value;
        }

    }

    public static class GetAccountBarDataResponseBodyMemberDurationDataList extends TeaModel {
        @NameInMap("key")
        public String key;

        @NameInMap("value")
        public String value;

        public static GetAccountBarDataResponseBodyMemberDurationDataList build(java.util.Map<String, ?> map) throws Exception {
            GetAccountBarDataResponseBodyMemberDurationDataList self = new GetAccountBarDataResponseBodyMemberDurationDataList();
            return TeaModel.build(map, self);
        }

        public GetAccountBarDataResponseBodyMemberDurationDataList setKey(String key) {
            this.key = key;
            return this;
        }
        public String getKey() {
            return this.key;
        }

        public GetAccountBarDataResponseBodyMemberDurationDataList setValue(String value) {
            this.value = value;
            return this;
        }
        public String getValue() {
            return this.value;
        }

    }

    public static class GetAccountBarDataResponseBodyPersonDataList extends TeaModel {
        @NameInMap("key")
        public String key;

        @NameInMap("value")
        public String value;

        public static GetAccountBarDataResponseBodyPersonDataList build(java.util.Map<String, ?> map) throws Exception {
            GetAccountBarDataResponseBodyPersonDataList self = new GetAccountBarDataResponseBodyPersonDataList();
            return TeaModel.build(map, self);
        }

        public GetAccountBarDataResponseBodyPersonDataList setKey(String key) {
            this.key = key;
            return this;
        }
        public String getKey() {
            return this.key;
        }

        public GetAccountBarDataResponseBodyPersonDataList setValue(String value) {
            this.value = value;
            return this;
        }
        public String getValue() {
            return this.value;
        }

    }

}
