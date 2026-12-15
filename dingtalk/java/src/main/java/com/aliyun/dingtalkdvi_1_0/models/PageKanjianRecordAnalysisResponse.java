// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class PageKanjianRecordAnalysisResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public PageKanjianRecordAnalysisResponseBody body;

    public static PageKanjianRecordAnalysisResponse build(java.util.Map<String, ?> map) throws Exception {
        PageKanjianRecordAnalysisResponse self = new PageKanjianRecordAnalysisResponse();
        return TeaModel.build(map, self);
    }

    public PageKanjianRecordAnalysisResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public PageKanjianRecordAnalysisResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public PageKanjianRecordAnalysisResponse setBody(PageKanjianRecordAnalysisResponseBody body) {
        this.body = body;
        return this;
    }
    public PageKanjianRecordAnalysisResponseBody getBody() {
        return this.body;
    }

}
