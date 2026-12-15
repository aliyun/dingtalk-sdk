// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class QueryRawAudioFileResponseBody extends TeaModel {
    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("result")
    public java.util.List<QueryRawAudioFileResponseBodyResult> result;

    @NameInMap("totalCount")
    public Long totalCount;

    public static QueryRawAudioFileResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryRawAudioFileResponseBody self = new QueryRawAudioFileResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryRawAudioFileResponseBody setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public QueryRawAudioFileResponseBody setResult(java.util.List<QueryRawAudioFileResponseBodyResult> result) {
        this.result = result;
        return this;
    }
    public java.util.List<QueryRawAudioFileResponseBodyResult> getResult() {
        return this.result;
    }

    public QueryRawAudioFileResponseBody setTotalCount(Long totalCount) {
        this.totalCount = totalCount;
        return this;
    }
    public Long getTotalCount() {
        return this.totalCount;
    }

    public static class QueryRawAudioFileResponseBodyResult extends TeaModel {
        @NameInMap("createTime")
        public Long createTime;

        @NameInMap("creatorUserId")
        public String creatorUserId;

        @NameInMap("duration")
        public Long duration;

        @NameInMap("fileId")
        public String fileId;

        @NameInMap("fileName")
        public String fileName;

        @NameInMap("fileSize")
        public Long fileSize;

        @NameInMap("sn")
        public String sn;

        public static QueryRawAudioFileResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            QueryRawAudioFileResponseBodyResult self = new QueryRawAudioFileResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public QueryRawAudioFileResponseBodyResult setCreateTime(Long createTime) {
            this.createTime = createTime;
            return this;
        }
        public Long getCreateTime() {
            return this.createTime;
        }

        public QueryRawAudioFileResponseBodyResult setCreatorUserId(String creatorUserId) {
            this.creatorUserId = creatorUserId;
            return this;
        }
        public String getCreatorUserId() {
            return this.creatorUserId;
        }

        public QueryRawAudioFileResponseBodyResult setDuration(Long duration) {
            this.duration = duration;
            return this;
        }
        public Long getDuration() {
            return this.duration;
        }

        public QueryRawAudioFileResponseBodyResult setFileId(String fileId) {
            this.fileId = fileId;
            return this;
        }
        public String getFileId() {
            return this.fileId;
        }

        public QueryRawAudioFileResponseBodyResult setFileName(String fileName) {
            this.fileName = fileName;
            return this;
        }
        public String getFileName() {
            return this.fileName;
        }

        public QueryRawAudioFileResponseBodyResult setFileSize(Long fileSize) {
            this.fileSize = fileSize;
            return this;
        }
        public Long getFileSize() {
            return this.fileSize;
        }

        public QueryRawAudioFileResponseBodyResult setSn(String sn) {
            this.sn = sn;
            return this;
        }
        public String getSn() {
            return this.sn;
        }

    }

}
