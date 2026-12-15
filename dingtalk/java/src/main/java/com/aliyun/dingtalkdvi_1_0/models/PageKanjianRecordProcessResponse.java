// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class PageKanjianRecordProcessResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public PageKanjianRecordProcessResponseBody body;

    public static PageKanjianRecordProcessResponse build(java.util.Map<String, ?> map) throws Exception {
        PageKanjianRecordProcessResponse self = new PageKanjianRecordProcessResponse();
        return TeaModel.build(map, self);
    }

    public PageKanjianRecordProcessResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public PageKanjianRecordProcessResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public PageKanjianRecordProcessResponse setBody(PageKanjianRecordProcessResponseBody body) {
        this.body = body;
        return this;
    }
    public PageKanjianRecordProcessResponseBody getBody() {
        return this.body;
    }

}
