// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianRecordsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListKanjianRecordsResponseBody body;

    public static ListKanjianRecordsResponse build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianRecordsResponse self = new ListKanjianRecordsResponse();
        return TeaModel.build(map, self);
    }

    public ListKanjianRecordsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListKanjianRecordsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListKanjianRecordsResponse setBody(ListKanjianRecordsResponseBody body) {
        this.body = body;
        return this;
    }
    public ListKanjianRecordsResponseBody getBody() {
        return this.body;
    }

}
