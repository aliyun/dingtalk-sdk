<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models;

use AlibabaCloud\Tea\Model;

class GetRightBookSumDataResponseBody extends Model
{
    /**
     * @var int
     */
    public $averageConcurrentUsed;

    /**
     * @var string
     */
    public $averageCount;

    /**
     * @var string
     */
    public $averageDuration;

    /**
     * @var int
     */
    public $averageMeetingDuration;

    /**
     * @var string
     */
    public $averagePerson;

    /**
     * @var int
     */
    public $maxConcurrentUsed;

    /**
     * @var int
     */
    public $sumConcurrentUsed;

    /**
     * @var int
     */
    public $totalCount;

    /**
     * @var int
     */
    public $totalDuration;

    /**
     * @var int
     */
    public $totalMeetingDuration;

    /**
     * @var int
     */
    public $totalPerson;
    protected $_name = [
        'averageConcurrentUsed' => 'averageConcurrentUsed',
        'averageCount' => 'averageCount',
        'averageDuration' => 'averageDuration',
        'averageMeetingDuration' => 'averageMeetingDuration',
        'averagePerson' => 'averagePerson',
        'maxConcurrentUsed' => 'maxConcurrentUsed',
        'sumConcurrentUsed' => 'sumConcurrentUsed',
        'totalCount' => 'totalCount',
        'totalDuration' => 'totalDuration',
        'totalMeetingDuration' => 'totalMeetingDuration',
        'totalPerson' => 'totalPerson',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->averageConcurrentUsed) {
            $res['averageConcurrentUsed'] = $this->averageConcurrentUsed;
        }
        if (null !== $this->averageCount) {
            $res['averageCount'] = $this->averageCount;
        }
        if (null !== $this->averageDuration) {
            $res['averageDuration'] = $this->averageDuration;
        }
        if (null !== $this->averageMeetingDuration) {
            $res['averageMeetingDuration'] = $this->averageMeetingDuration;
        }
        if (null !== $this->averagePerson) {
            $res['averagePerson'] = $this->averagePerson;
        }
        if (null !== $this->maxConcurrentUsed) {
            $res['maxConcurrentUsed'] = $this->maxConcurrentUsed;
        }
        if (null !== $this->sumConcurrentUsed) {
            $res['sumConcurrentUsed'] = $this->sumConcurrentUsed;
        }
        if (null !== $this->totalCount) {
            $res['totalCount'] = $this->totalCount;
        }
        if (null !== $this->totalDuration) {
            $res['totalDuration'] = $this->totalDuration;
        }
        if (null !== $this->totalMeetingDuration) {
            $res['totalMeetingDuration'] = $this->totalMeetingDuration;
        }
        if (null !== $this->totalPerson) {
            $res['totalPerson'] = $this->totalPerson;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return GetRightBookSumDataResponseBody
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['averageConcurrentUsed'])) {
            $model->averageConcurrentUsed = $map['averageConcurrentUsed'];
        }
        if (isset($map['averageCount'])) {
            $model->averageCount = $map['averageCount'];
        }
        if (isset($map['averageDuration'])) {
            $model->averageDuration = $map['averageDuration'];
        }
        if (isset($map['averageMeetingDuration'])) {
            $model->averageMeetingDuration = $map['averageMeetingDuration'];
        }
        if (isset($map['averagePerson'])) {
            $model->averagePerson = $map['averagePerson'];
        }
        if (isset($map['maxConcurrentUsed'])) {
            $model->maxConcurrentUsed = $map['maxConcurrentUsed'];
        }
        if (isset($map['sumConcurrentUsed'])) {
            $model->sumConcurrentUsed = $map['sumConcurrentUsed'];
        }
        if (isset($map['totalCount'])) {
            $model->totalCount = $map['totalCount'];
        }
        if (isset($map['totalDuration'])) {
            $model->totalDuration = $map['totalDuration'];
        }
        if (isset($map['totalMeetingDuration'])) {
            $model->totalMeetingDuration = $map['totalMeetingDuration'];
        }
        if (isset($map['totalPerson'])) {
            $model->totalPerson = $map['totalPerson'];
        }

        return $model;
    }
}
